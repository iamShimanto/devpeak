"use strict";
// Tests for dashboard. Boots the server on a test port.
const test = require("node:test");
const assert = require("node:assert/strict");
const { createServer } = require("./server.js");

let base;
let server;

test.before(async () => {
  server = createServer();
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  base = "http://127.0.0.1:" + server.address().port;
});

test.after(() => new Promise((resolve) => server.close(resolve)));

async function request(path, options) {
  const res = await fetch(base + path, options);
  const text = await res.text();
  let body = null;
  try {
    body = JSON.parse(text);
  } catch (err) {
    body = null;
  }
  return { status: res.status, headers: res.headers, body, text };
}

function json(method, body, token) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = "Bearer " + token;
  return { method, headers, body: JSON.stringify(body) };
}

async function login(username) {
  const res = await request("/api/login", json("POST", {
    username, password: username + "-dev-only",
  }));
  assert.equal(res.status, 200);
  return res.body.token;
}

test("health answers and the shell page loads", async () => {
  const health = await request("/health");
  assert.equal(health.status, 200);
  const home = await request("/");
  assert.equal(home.status, 200);
  assert.match(home.text, /Dashboard/);
});

test("widgets refuse unauthenticated requests", async () => {
  const res = await request("/api/widgets");
  assert.equal(res.status, 401);
});

test("a user sees only their own widgets, never billing", async () => {
  const token = await login("alice");
  const res = await request("/api/widgets", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.equal(res.status, 200);
  assert.ok(res.body.widgets.every((w) => w.owner === "alice"));
  assert.ok(res.body.widgets.every((w) => w.kind !== "billing"));
});

test("an admin sees the billing widget", async () => {
  const token = await login("admin");
  const res = await request("/api/widgets", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.ok(res.body.widgets.some((w) => w.kind === "billing"));
});

test("a user cannot read another user's widget", async () => {
  const alice = await login("alice");
  const res = await request("/api/widgets/w-3", { headers: {
    Authorization: "Bearer " + alice,
  } });
  assert.equal(res.status, 403);
  const bob = await login("bob");
  const own = await request("/api/widgets/w-3", { headers: {
    Authorization: "Bearer " + bob,
  } });
  assert.equal(own.status, 200);
});

test("the audit log is admin-only", async () => {
  const alice = await login("alice");
  const refused = await request("/api/audit", { headers: {
    Authorization: "Bearer " + alice,
  } });
  assert.equal(refused.status, 403);
  const admin = await login("admin");
  const allowed = await request("/api/audit", { headers: {
    Authorization: "Bearer " + admin,
  } });
  assert.equal(allowed.status, 200);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

"use strict";
// Tests for saas-starter. Boots the server on a test port.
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
  assert.ok(res.body.token);
  return res.body.token;
}

test("health answers", async () => {
  const res = await request("/health");
  assert.equal(res.status, 200);
  assert.equal(res.body.ok, true);
});

test("login returns a token and an HttpOnly cookie", async () => {
  const res = await request("/api/login", json("POST", {
    username: "alice", password: "alice-dev-only",
  }));
  assert.equal(res.status, 200);
  assert.ok(res.body.token);
  const cookie = res.headers.get("set-cookie") || "";
  assert.match(cookie, /HttpOnly/);
  assert.match(cookie, /SameSite=Lax/);
});

test("login refuses a wrong password", async () => {
  const res = await request("/api/login", json("POST", {
    username: "alice", password: "not-the-password",
  }));
  assert.equal(res.status, 401);
});

test("protected routes refuse unauthenticated requests", async () => {
  for (const path of ["/api/me", "/api/dashboard", "/api/orders",
                      "/api/admin/users"]) {
    const res = await request(path);
    assert.equal(res.status, 401, path);
  }
});

test("a user sees only their own orders", async () => {
  const token = await login("alice");
  const res = await request("/api/orders", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.equal(res.status, 200);
  assert.ok(res.body.orders.every((o) => o.owner === "alice"));
});

test("a user cannot read another user's order", async () => {
  const token = await login("alice");
  const res = await request("/api/orders/ord-2", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.equal(res.status, 403);
  const admin = await login("admin");
  const adminRes = await request("/api/orders/ord-2", { headers: {
    Authorization: "Bearer " + admin,
  } });
  assert.equal(adminRes.status, 200);
});

test("admin routes refuse plain users", async () => {
  const token = await login("alice");
  const res = await request("/api/admin/users", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.equal(res.status, 403);
  const admin = await login("admin");
  const adminRes = await request("/api/admin/users", { headers: {
    Authorization: "Bearer " + admin,
  } });
  assert.equal(adminRes.status, 200);
  assert.ok(!JSON.stringify(adminRes.body).includes("dev-only"));
});

test("search treats the query as literal text", async () => {
  const token = await login("alice");
  const res = await request("/api/search?q=%27%20OR%20%271%27%3D%271",
    { headers: { Authorization: "Bearer " + token } });
  assert.equal(res.status, 200);
  assert.deepEqual(res.body.results, []);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

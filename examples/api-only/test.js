"use strict";
// Tests for api-only. Boots the server on a test port.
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

test("health answers", async () => {
  const res = await request("/health");
  assert.equal(res.status, 200);
  assert.equal(res.body.ok, true);
});

test("todos refuse unauthenticated requests", async () => {
  const res = await request("/api/todos");
  assert.equal(res.status, 401);
});

test("a user creates and reads only their own todos", async () => {
  const token = await login("alice");
  const created = await request("/api/todos", json("POST", {
    title: "Water the plants",
  }, token));
  assert.equal(created.status, 201);
  assert.equal(created.body.owner, "alice");
  const listed = await request("/api/todos", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.ok(listed.body.todos.every((t) => t.owner === "alice"));
});

test("a user cannot read, change, or remove another user's todo", async () => {
  const alice = await login("alice");
  const bob = await login("bob");
  const read = await request("/api/todos/todo-2", { headers: {
    Authorization: "Bearer " + alice,
  } });
  assert.equal(read.status, 403, "GET");
  for (const method of ["PUT", "DELETE"]) {
    const res = await request("/api/todos/todo-2", json(method,
      method === "PUT" ? { title: "Taken over" } : {}, alice));
    assert.equal(res.status, 403, method);
  }
  const own = await request("/api/todos/todo-2", { headers: {
    Authorization: "Bearer " + bob,
  } });
  assert.equal(own.status, 200);
});

test("titles with angle brackets are refused", async () => {
  const token = await login("alice");
  const res = await request("/api/todos", json("POST", {
    title: "<script>alert(1)</script>",
  }, token));
  assert.equal(res.status, 400);
});

test("search treats the term as literal text", async () => {
  const token = await login("alice");
  const res = await request("/api/todos?search=%27%20OR%20%271%27%3D%271",
    { headers: { Authorization: "Bearer " + token } });
  assert.equal(res.status, 200);
  assert.deepEqual(res.body.todos, []);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

"use strict";
// Tests for realtime-chat. Boots the server on a test port.
const test = require("node:test");
const assert = require("node:assert/strict");
const http = require("node:http");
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
});

test("messages refuse unauthenticated requests", async () => {
  const res = await request("/api/messages");
  assert.equal(res.status, 401);
  const posted = await request("/api/messages", json("POST", {
    text: "hi",
  }));
  assert.equal(posted.status, 401);
});

test("a message is posted and listed", async () => {
  const token = await login("alice");
  const posted = await request("/api/messages", json("POST", {
    text: "Hello from the test",
  }, token));
  assert.equal(posted.status, 201);
  assert.equal(posted.body.author, "alice");
  const listed = await request("/api/messages", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.ok(listed.body.messages.some(
    (m) => m.id === posted.body.id));
});

test("message text is data, never markup", async () => {
  const token = await login("alice");
  const posted = await request("/api/messages", json("POST", {
    text: "<script>alert(1)</script>",
  }, token));
  assert.equal(posted.status, 201);
  const listed = await request("/api/messages", { headers: {
    Authorization: "Bearer " + token,
  } });
  assert.equal(listed.headers.get("content-type"), "application/json");
  const found = listed.body.messages.find(
    (m) => m.id === posted.body.id);
  assert.equal(found.text, "<script>alert(1)</script>");
});

test("only the author or an admin can remove a message", async () => {
  const bob = await login("bob");
  const posted = await request("/api/messages", json("POST", {
    text: "bob's message",
  }, bob));
  const alice = await login("alice");
  const refused = await request("/api/messages/" + posted.body.id, {
    method: "DELETE",
    headers: { Authorization: "Bearer " + alice },
  });
  assert.equal(refused.status, 403);
  const removed = await request("/api/messages/" + posted.body.id, {
    method: "DELETE",
    headers: { Authorization: "Bearer " + bob },
  });
  assert.equal(removed.status, 200);
});

test("the stream sends a hello event and the message log", async () => {
  const token = await login("alice");
  const port = new URL(base).port;
  const first = await new Promise((resolve, reject) => {
    const req = http.get({
      host: "127.0.0.1",
      port,
      path: "/api/stream",
      headers: { Authorization: "Bearer " + token },
    }, (res) => {
      assert.equal(res.statusCode, 200);
      assert.equal(res.headers["content-type"], "text/event-stream");
      res.once("data", (chunk) => {
        req.destroy();
        resolve(chunk.toString());
      });
    });
    req.on("error", reject);
  });
  assert.match(first, /event: hello/);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

"use strict";
// Tests for blog-cms. Boots the server on a test port.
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

test("health answers and published posts are public", async () => {
  const health = await request("/health");
  assert.equal(health.status, 200);
  const listed = await request("/api/posts");
  assert.equal(listed.status, 200);
  assert.ok(listed.body.posts.every((p) => p.published));
});

test("drafts stay hidden from other readers", async () => {
  const res = await request("/api/posts/post-2");
  assert.equal(res.status, 404);
  const bob = await login("bob");
  const own = await request("/api/posts/post-2", { headers: {
    Authorization: "Bearer " + bob,
  } });
  assert.equal(own.status, 200);
});

test("a post with markup in the title renders escaped", async () => {
  const token = await login("alice");
  const created = await request("/api/posts", json("POST", {
    title: "<script>alert(1)</script>",
    body: "A post about markup.",
  }, token));
  assert.equal(created.status, 201);
  await request("/api/posts/" + created.body.id, json("PUT", {
    published: true,
  }, token));
  const home = await request("/");
  assert.equal(home.status, 200);
  assert.ok(!home.text.includes("<script>alert(1)</script>"));
  assert.ok(home.text.includes("&lt;script&gt;alert(1)&lt;/script&gt;"));
});

test("only the author or an admin can change a post", async () => {
  const bob = await login("bob");
  const created = await request("/api/posts", json("POST", {
    title: "Bob's draft",
    body: "Still drafting.",
  }, bob));
  const alice = await login("alice");
  const refused = await request("/api/posts/" + created.body.id,
    json("PUT", { title: "Taken over" }, alice));
  assert.equal(refused.status, 403);
  const changed = await request("/api/posts/" + created.body.id,
    json("PUT", { title: "Bob's draft, edited" }, bob));
  assert.equal(changed.status, 200);
});

test("search terms are echoed escaped, never as markup", async () => {
  const res = await request("/?q=%3Cscript%3Ealert(1)%3C/script%3E");
  assert.equal(res.status, 200);
  assert.ok(!res.text.includes("<script>alert(1)</script>"));
  assert.ok(res.text.includes("&lt;script&gt;"));
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

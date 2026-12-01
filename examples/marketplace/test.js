"use strict";
// Tests for marketplace. Boots the server on a test port.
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

test("health answers and listings are public", async () => {
  const health = await request("/health");
  assert.equal(health.status, 200);
  const listed = await request("/api/listings");
  assert.equal(listed.status, 200);
  assert.equal(listed.body.listings.length, 2);
});

test("creating a listing needs a signed-in seller", async () => {
  const refused = await request("/api/listings", json("POST", {
    title: "Chair", price: 500,
  }));
  assert.equal(refused.status, 401);
  const token = await login("alice");
  const created = await request("/api/listings", json("POST", {
    title: "Chair", price: 500,
  }, token));
  assert.equal(created.status, 201);
  assert.equal(created.body.seller, "alice");
  assert.equal(created.body.state, "listed");
});

test("only the seller or an admin can change a listing", async () => {
  const bob = await login("bob");
  const refused = await request("/api/listings/list-1",
    json("PUT", { title: "Taken over" }, bob));
  assert.equal(refused.status, 403);
  const alice = await login("alice");
  const changed = await request("/api/listings/list-1",
    json("PUT", { price: 14000 }, alice));
  assert.equal(changed.status, 200);
  assert.equal(changed.body.price, 14000);
});

test("purchase follows listed, reserved, sold — and stops there", async () => {
  const bob = await login("bob");
  const reserved = await request("/api/listings/list-1/purchase",
    json("POST", {}, bob));
  assert.equal(reserved.status, 200);
  assert.equal(reserved.body.state, "reserved");
  // Carol is a third buyer: not the seller, not the reserver.
  const carol = await login("carol");
  const stolen = await request("/api/listings/list-1/purchase",
    json("POST", {}, carol));
  assert.equal(stolen.status, 409);
  const sold = await request("/api/listings/list-1/purchase",
    json("POST", {}, bob));
  assert.equal(sold.status, 200);
  assert.equal(sold.body.state, "sold");
  const again = await request("/api/listings/list-1/purchase",
    json("POST", {}, bob));
  assert.equal(again.status, 409);
});

test("the seller cannot buy their own item", async () => {
  const alice = await login("alice");
  const res = await request("/api/listings/list-1/purchase",
    json("POST", {}, alice));
  assert.equal(res.status, 403);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

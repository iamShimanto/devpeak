"use strict";
// Tests for ecommerce. Boots the server on a test port.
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

test("health answers and products are public", async () => {
  const health = await request("/health");
  assert.equal(health.status, 200);
  const products = await request("/api/products");
  assert.equal(products.status, 200);
  assert.equal(products.body.products.length, 3);
});

test("checkout refuses unauthenticated requests", async () => {
  const res = await request("/api/checkout", json("POST", {
    items: [{ productId: "p1", qty: 1 }],
  }));
  assert.equal(res.status, 401);
});

test("checkout totals from server prices, never client prices", async () => {
  const token = await login("alice");
  const res = await request("/api/checkout", json("POST", {
    items: [{ productId: "p1", qty: 2 }],
    total: 1,
    price: 1,
  }, token));
  assert.equal(res.status, 201);
  assert.equal(res.body.total, 9800);
  assert.equal(res.body.owner, "alice");
});

test("checkout refuses unknown products and bad quantities", async () => {
  const token = await login("alice");
  const badProduct = await request("/api/checkout", json("POST", {
    items: [{ productId: "p9", qty: 1 }],
  }, token));
  assert.equal(badProduct.status, 400);
  const badQty = await request("/api/checkout", json("POST", {
    items: [{ productId: "p1", qty: 0 }],
  }, token));
  assert.equal(badQty.status, 400);
});

test("a user cannot read another user's order", async () => {
  const alice = await login("alice");
  const res = await request("/api/orders/ord-1", { headers: {
    Authorization: "Bearer " + alice,
  } });
  assert.equal(res.status, 200);
  const bob = await login("bob");
  const other = await request("/api/orders/ord-1", { headers: {
    Authorization: "Bearer " + bob,
  } });
  assert.equal(other.status, 403);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

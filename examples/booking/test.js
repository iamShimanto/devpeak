"use strict";
// Tests for booking. Boots the server on a test port.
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

test("health answers and slots are public", async () => {
  const health = await request("/health");
  assert.equal(health.status, 200);
  const slots = await request("/api/slots");
  assert.equal(slots.status, 200);
  assert.equal(slots.body.slots.length, 3);
});

test("booking refuses unauthenticated requests", async () => {
  const res = await request("/api/bookings", json("POST", {
    slotId: "slot-1",
  }));
  assert.equal(res.status, 401);
});

test("a slot cannot be double-booked", async () => {
  const alice = await login("alice");
  const first = await request("/api/bookings", json("POST", {
    slotId: "slot-1",
  }, alice));
  assert.equal(first.status, 201);
  const bob = await login("bob");
  const second = await request("/api/bookings", json("POST", {
    slotId: "slot-1",
  }, bob));
  assert.equal(second.status, 409);
});

test("cancelling frees the slot again", async () => {
  const alice = await login("alice");
  const booked = await request("/api/bookings", json("POST", {
    slotId: "slot-2",
  }, alice));
  assert.equal(booked.status, 201);
  const cancelled = await request("/api/bookings/" + booked.body.id, {
    method: "DELETE",
    headers: { Authorization: "Bearer " + alice },
  });
  assert.equal(cancelled.status, 200);
  const bob = await login("bob");
  const again = await request("/api/bookings", json("POST", {
    slotId: "slot-2",
  }, bob));
  assert.equal(again.status, 201);
});

test("unknown slots are refused", async () => {
  const alice = await login("alice");
  const res = await request("/api/bookings", json("POST", {
    slotId: "slot-99",
  }, alice));
  assert.equal(res.status, 400);
});

test("a user cannot read or cancel another user's booking", async () => {
  const alice = await login("alice");
  const booked = await request("/api/bookings", json("POST", {
    slotId: "slot-3",
  }, alice));
  const bob = await login("bob");
  const read = await request("/api/bookings/" + booked.body.id, {
    headers: { Authorization: "Bearer " + bob },
  });
  assert.equal(read.status, 403);
  const cancelled = await request("/api/bookings/" + booked.body.id, {
    method: "DELETE",
    headers: { Authorization: "Bearer " + bob },
  });
  assert.equal(cancelled.status, 403);
});

test("responses carry security headers", async () => {
  const res = await request("/health");
  assert.equal(res.headers.get("x-content-type-options"), "nosniff");
  assert.equal(res.headers.get("x-frame-options"), "DENY");
});

"use strict";
// Tests for the mobile-app example's offline queue.
const test = require("node:test");
const assert = require("node:assert/strict");
const { OfflineQueue } = require("./offline-queue.js");

test("enqueued loans wait in order", () => {
  const queue = new OfflineQueue();
  const first = queue.enqueue({ title: "First loan", amount: 500 });
  const second = queue.enqueue({ title: "Second loan", amount: 700 });
  assert.equal(queue.pending().length, 2);
  assert.equal(queue.pending()[0].id, first.id);
  assert.equal(queue.pending()[1].id, second.id);
});

test("a bad loan is rejected at enqueue", () => {
  const queue = new OfflineQueue();
  assert.throws(() => queue.enqueue({ title: "", amount: 500 }), /title/);
  assert.throws(() => queue.enqueue({ title: "Loan", amount: 0 }), /amount/);
  assert.equal(queue.pending().length, 0);
});

test("draining sends in order and clears the queue", () => {
  const queue = new OfflineQueue();
  queue.enqueue({ title: "First loan", amount: 500 });
  queue.enqueue({ title: "Second loan", amount: 700 });
  const sent = queue.drain(() => true);
  assert.equal(sent.length, 2);
  assert.equal(queue.pending().length, 0);
});

test("a failed item stays queued and is retried", () => {
  const queue = new OfflineQueue();
  queue.enqueue({ title: "First loan", amount: 500 });
  const sent = queue.drain(() => false);
  assert.equal(sent.length, 0);
  assert.equal(queue.pending().length, 1);
  assert.equal(queue.pending()[0].attempts, 1);
  const sentLater = queue.drain(() => true);
  assert.equal(sentLater.length, 1);
  assert.equal(queue.pending().length, 0);
});

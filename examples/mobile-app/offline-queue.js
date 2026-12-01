"use strict";
// offline-queue.js — the mobile-app example's offline queue.
// Pure logic, no framework: a loan created offline is queued and
// drains in order when the connection returns. A failed item stays
// queued; a bad item (no title, bad amount) is rejected at enqueue.
// Executed here with node --test (see offline-queue.test.js).
class OfflineQueue {
  constructor() {
    this.items = [];
    this.nextId = 1;
  }

  enqueue(loan) {
    if (typeof loan.title !== "string" || loan.title.trim() === ""
        || loan.title.length > 120) {
      throw new Error("title (1-120) is required");
    }
    if (!Number.isInteger(loan.amount) || loan.amount < 1) {
      throw new Error("amount must be a positive integer");
    }
    const item = { id: "q-" + this.nextId, title: loan.title.trim(),
                   amount: loan.amount, attempts: 0 };
    this.nextId += 1;
    this.items.push(item);
    return item;
  }

  pending() {
    return this.items.slice();
  }

  // Drain in order. sendOne returns true when the item reached the
  // server. A failed item stays queued and is retried next time.
  drain(sendOne) {
    const sent = [];
    while (this.items.length > 0) {
      const item = this.items[0];
      item.attempts += 1;
      if (!sendOne(item)) break;
      sent.push(this.items.shift());
    }
    return sent;
  }
}

module.exports = { OfflineQueue };

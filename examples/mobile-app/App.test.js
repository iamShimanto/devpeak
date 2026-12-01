"use strict";
// Tests for the mobile-app example's screen definitions.
const test = require("node:test");
const assert = require("node:assert/strict");
const { SCREENS } = require("./App.js");

test("the app defines three screens", () => {
  assert.equal(SCREENS.length, 3);
  assert.deepEqual(SCREENS.map((s) => s.name),
    ["LoansList", "LoanDetail", "AddLoan"]);
});

test("the add screen validates its fields", () => {
  const add = SCREENS.find((s) => s.name === "AddLoan");
  const title = add.fields.find((f) => f.name === "title");
  assert.equal(title.required, true);
  assert.equal(title.maxLength, 120);
  const amount = add.fields.find((f) => f.name === "amount");
  assert.equal(amount.type, "number");
});

test("the list screen names its empty and error states", () => {
  const list = SCREENS.find((s) => s.name === "LoansList");
  assert.match(list.emptyState, /No loans/);
  assert.match(list.errorState, /retry/);
});

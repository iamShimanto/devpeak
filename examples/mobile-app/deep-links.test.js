"use strict";
// Tests for the mobile-app example's deep links.
const test = require("node:test");
const assert = require("node:assert/strict");
const { parseDeepLink } = require("./deep-links.js");

test("a loans link lands on the list screen", () => {
  const target = parseDeepLink("devpeak-loans://loans");
  assert.equal(target.screen, "LoansList");
  assert.equal(target.fallback, false);
});

test("a loan link lands on the detail screen with the id", () => {
  const target = parseDeepLink("devpeak-loans://loan/loan-42");
  assert.equal(target.screen, "LoanDetail");
  assert.equal(target.params.loanId, "loan-42");
  assert.equal(target.fallback, false);
});

test("an add link lands on the add screen", () => {
  const target = parseDeepLink("devpeak-loans://add");
  assert.equal(target.screen, "AddLoan");
  assert.equal(target.fallback, false);
});

test("an unknown screen falls back to the list", () => {
  const target = parseDeepLink("devpeak-loans://settings");
  assert.equal(target.screen, "LoansList");
  assert.equal(target.fallback, true);
});

test("a loan link without an id falls back to the list", () => {
  const target = parseDeepLink("devpeak-loans://loan/");
  assert.equal(target.screen, "LoansList");
  assert.equal(target.fallback, true);
});

test("a foreign scheme falls back to the list", () => {
  const target = parseDeepLink("https://example.com/loans");
  assert.equal(target.screen, "LoansList");
  assert.equal(target.fallback, true);
});

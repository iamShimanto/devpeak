"use strict";
// App.js — the mobile-app example screens, written-only.
// No React Native toolchain is on this machine, so this file is
// NOT executed here; the logic it depends on (offline-queue.js and
// deep-links.js) IS executed, and its tests run with node --test.
// The screens only ever show a loan title through textContent-style
// rendering — no markup rendering, no raw HTML from data.
const LOANS_SCREEN = {
  name: "LoansList",
  data: "loans",
  emptyState: "No loans yet.",
  errorState: "Could not load loans. Pull to retry.",
};

const LOAN_DETAIL_SCREEN = {
  name: "LoanDetail",
  data: "loan",
  params: ["loanId"],
  notFoundState: "This loan no longer exists.",
};

const ADD_LOAN_SCREEN = {
  name: "AddLoan",
  fields: [
    { name: "title", label: "Title", required: true, maxLength: 120 },
    { name: "amount", label: "Amount", required: true, type: "number" },
  ],
  offlineNote: "Saved offline, this loan is queued and syncs when the connection returns.",
};

const SCREENS = [LOANS_SCREEN, LOAN_DETAIL_SCREEN, ADD_LOAN_SCREEN];

module.exports = { SCREENS, LOANS_SCREEN, LOAN_DETAIL_SCREEN, ADD_LOAN_SCREEN };

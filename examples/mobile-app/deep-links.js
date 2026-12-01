"use strict";
// deep-links.js — the mobile-app example's deep-link routing.
// Pure logic, no framework: every link lands on a named screen with
// the right parameters, or on a named fallback. Executed here with
// node --test (see deep-links.test.js).
const SCREENS = {
  LoansList: { params: [] },
  LoanDetail: { params: ["loanId"] },
  AddLoan: { params: [] },
};

function parseDeepLink(raw) {
  let url;
  try {
    url = new URL(raw);
  } catch (err) {
    return { screen: "LoansList", params: {}, fallback: true,
             reason: "not a link" };
  }
  if (url.protocol !== "devpeak-loans:") {
    return { screen: "LoansList", params: {}, fallback: true,
             reason: "unknown scheme" };
  }
  const host = url.hostname;
  if (host === "loans") {
    return { screen: "LoansList", params: {}, fallback: false };
  }
  if (host === "loan") {
    const loanId = url.pathname.replace(/^\//, "");
    if (!loanId) {
      return { screen: "LoansList", params: {}, fallback: true,
               reason: "missing loan id" };
    }
    return { screen: "LoanDetail", params: { loanId }, fallback: false };
  }
  if (host === "add") {
    return { screen: "AddLoan", params: {}, fallback: false };
  }
  return { screen: "LoansList", params: {}, fallback: true,
           reason: "unknown screen" };
}

module.exports = { parseDeepLink, SCREENS };

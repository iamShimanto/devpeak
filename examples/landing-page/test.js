"use strict";
// Tests for landing-page. The page is static: these checks run
// against the files on disk (no server, no network).
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const js = fs.readFileSync(path.join(__dirname, "app.js"), "utf8");
const css = fs.readFileSync(path.join(__dirname, "styles.css"), "utf8");

test("the page has a title, a heading, and a quote form", () => {
  assert.match(html, /<title>[^<]+<\/title>/);
  assert.match(html, /<h1>/);
  assert.match(html, /id="quote-form"/);
  assert.match(html, /id="quote-message"/);
});

test("the form asks for name, email, and project", () => {
  assert.match(html, /id="name"/);
  assert.match(html, /id="email"/);
  assert.match(html, /id="project"/);
});

test("the page loads its stylesheet and script locally", () => {
  assert.match(html, /href="\/styles.css"/);
  assert.match(html, /src="\/app.js"/);
  assert.ok(css.length > 0);
  assert.ok(js.length > 0);
});

test("the script renders messages as text, never as markup", () => {
  assert.ok(js.includes("textContent"));
  assert.ok(!js.includes("innerHTML"));
});

test("the script validates the email before accepting", () => {
  assert.ok(js.includes("validEmail"));
  assert.ok(js.includes("validEmail(value)"));
  assert.ok(js.includes("test(value)"));
});

"use strict";
// Tests for portfolio. The page is static: these checks run
// against the files on disk (no server, no network).
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const js = fs.readFileSync(path.join(__dirname, "app.js"), "utf8");

test("the page has a title, a heading, and a work list", () => {
  assert.match(html, /<title>[^<]+<\/title>/);
  assert.match(html, /<h1>/);
  assert.match(html, /id="work-list"/);
});

test("the work list links to three projects", () => {
  const links = html.match(/href="\/work\/[^"]+"/g) || [];
  assert.equal(links.length, 3);
});

test("the contact email is a mail link, not a form", () => {
  assert.match(html, /href="mailto:/);
  assert.ok(!html.includes("<form"));
});

test("the script writes with textContent, never as markup", () => {
  assert.ok(js.includes("textContent"));
  assert.ok(!js.includes("innerHTML"));
});

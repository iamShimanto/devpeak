"use strict";
// blog-cms — posts with authors, publishing, and an HTML page that
// escapes everything it renders. A title is data, never markup.
// Dev-only example: short wordy credentials, in-memory data, no
// real secrets.
// Run: node server.js (PORT, default 37106). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37106);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const POSTS = [
  { id: "post-1", author: "alice", title: "Welcome to the blog",
    body: "First post. More to come.", published: true },
  { id: "post-2", author: "bob", title: "Draft notes",
    body: "Not published yet.", published: false },
];
let nextPost = 3;

function tokenFor(username) {
  const sig = crypto.createHash("sha256")
    .update(username + ":" + SESSION_SECRET)
    .digest("hex").slice(0, 16);
  return "dev-token-" + username + "-" + sig;
}

function usernameFromAuth(req) {
  const header = req.headers.authorization || "";
  const prefix = "Bearer dev-token-";
  if (!header.startsWith(prefix)) return null;
  const rest = header.slice(prefix.length);
  const username = rest.split("-")[0];
  if (!USERS[username]) return null;
  if (rest !== tokenFor(username).slice("dev-token-".length)) return null;
  return username;
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function sendJson(res, status, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(status, {
    "Content-Type": "application/json",
    "Content-Length": Buffer.byteLength(body),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
  });
  res.end(body);
}

function sendHtml(res, status, html) {
  res.writeHead(status, {
    "Content-Type": "text/html; charset=utf-8",
    "Content-Length": Buffer.byteLength(html),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
  });
  res.end(html);
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let size = 0;
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size > 100000) {
        reject(new Error("body too large"));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => {
      const text = Buffer.concat(chunks).toString("utf8");
      if (!text) {
        resolve({});
        return;
      }
      try {
        resolve(JSON.parse(text));
      } catch (err) {
        reject(err);
      }
    });
    req.on("error", reject);
  });
}

function needAuth(req, res) {
  const username = usernameFromAuth(req);
  if (!username) {
    sendJson(res, 401, { error: "unauthorized" });
    return null;
  }
  return username;
}

function validText(value, max) {
  return typeof value === "string" && value.trim() !== ""
    && value.length <= max;
}

function handleHealth(_req, res) {
  sendJson(res, 200, { ok: true, version: "0.1.0" });
}

async function handleLogin(req, res) {
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  const user = USERS[body.username];
  if (!user || user.password !== body.password) {
    sendJson(res, 401, { error: "invalid login" });
    return;
  }
  sendJson(res, 200, { token: tokenFor(body.username) });
}

function handleHome(_req, res, url) {
  // The search term is echoed back into the page — escaped, so it
  // is text on the page, never markup.
  const q = url.searchParams.get("q") || "";
  const published = POSTS.filter((p) => p.published
    && (q === "" || p.title.includes(q) || p.body.includes(q)));
  let items = "";
  for (const post of published) {
    items += "<article><h2>" + escapeHtml(post.title) + "</h2><p>"
      + escapeHtml(post.body) + "</p><p>by "
      + escapeHtml(post.author) + "</p></article>";
  }
  const html = "<!doctype html><html><head><title>Blog</title></head>"
    + "<body><h1>Blog</h1>"
    + (q === "" ? "" : "<p>Results for " + escapeHtml(q) + "</p>")
    + items + "</body></html>";
  sendHtml(res, 200, html);
}

function handleListPosts(_req, res) {
  const published = POSTS.filter((p) => p.published);
  sendJson(res, 200, { posts: published });
}

function handleGetPost(req, res, id) {
  const post = POSTS.find((p) => p.id === id);
  if (!post) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  const username = usernameFromAuth(req);
  const isAdmin = username && USERS[username].role === "admin";
  if (!post.published && post.author !== username && !isAdmin) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  sendJson(res, 200, post);
}

async function handleCreatePost(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (!validText(body.title, 120) || !validText(body.body, 5000)) {
    sendJson(res, 400, {
      error: "title (1-120) and body (1-5000) are required",
    });
    return;
  }
  const post = { id: "post-" + nextPost, author: username,
                 title: body.title.trim(), body: body.body.trim(),
                 published: false };
  nextPost += 1;
  POSTS.push(post);
  sendJson(res, 201, post);
}

function findOwnedPost(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return null;
  const post = POSTS.find((p) => p.id === id);
  if (!post) {
    sendJson(res, 404, { error: "not found" });
    return null;
  }
  const isAdmin = USERS[username].role === "admin";
  if (post.author !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return null;
  }
  return { username, post };
}

async function handleUpdatePost(req, res, id) {
  const found = findOwnedPost(req, res, id);
  if (!found) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (body.title !== undefined && !validText(body.title, 120)) {
    sendJson(res, 400, { error: "title must be 1-120 chars" });
    return;
  }
  if (body.body !== undefined && !validText(body.body, 5000)) {
    sendJson(res, 400, { error: "body must be 1-5000 chars" });
    return;
  }
  if (body.title !== undefined) found.post.title = body.title.trim();
  if (body.body !== undefined) found.post.body = body.body.trim();
  if (typeof body.published === "boolean") {
    found.post.published = body.published;
  }
  sendJson(res, 200, found.post);
}

function handleDeletePost(req, res, id) {
  const found = findOwnedPost(req, res, id);
  if (!found) return;
  const index = POSTS.indexOf(found.post);
  POSTS.splice(index, 1);
  sendJson(res, 200, { deleted: id });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/") {
    handleHome(req, res, url);
  } else if (req.method === "GET" && path === "/api/posts") {
    handleListPosts(req, res);
  } else if (req.method === "POST" && path === "/api/posts") {
    handleCreatePost(req, res);
  } else if (path.startsWith("/api/posts/")) {
    const id = path.slice("/api/posts/".length);
    if (req.method === "GET") handleGetPost(req, res, id);
    else if (req.method === "PUT") handleUpdatePost(req, res, id);
    else if (req.method === "DELETE") handleDeletePost(req, res, id);
    else sendJson(res, 405, { error: "method not allowed" });
  } else {
    sendJson(res, 404, { error: "not found" });
  }
}

function createServer() {
  return http.createServer(handler);
}

if (require.main === module) {
  const server = createServer();
  server.listen(PORT, "127.0.0.1", () => {
    console.log("ready port=" + PORT);
  });
}

module.exports = { createServer };

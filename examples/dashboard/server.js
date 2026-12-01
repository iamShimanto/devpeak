"use strict";
// dashboard — role-based widgets and an audit log, plus a small
// frontend that keeps its token in memory only (never in storage)
// and renders everything with textContent. Dev-only example: short
// wordy credentials, in-memory data, no real secrets.
// Run: node server.js (PORT, default 37107). Test: node --test test.js.
const crypto = require("node:crypto");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");

const PORT = Number(process.env.PORT || 37107);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const WIDGETS = [
  { id: "w-1", owner: "alice", kind: "activity", title: "Recent activity" },
  { id: "w-2", owner: "alice", kind: "orders", title: "Your orders" },
  { id: "w-3", owner: "bob", kind: "activity", title: "Recent activity" },
  { id: "w-4", owner: "admin", kind: "billing", title: "Billing" },
];
let nextWidget = 5;

const AUDIT = [
  { id: "a-1", actor: "admin", action: "signed in", at: 1 },
  { id: "a-2", actor: "alice", action: "viewed dashboard", at: 2 },
];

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

function sendFile(res, status, file, type) {
  const body = fs.readFileSync(path.join(__dirname, file));
  res.writeHead(status, {
    "Content-Type": type,
    "Content-Length": body.length,
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
  });
  res.end(body);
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

function needRole(req, res, role) {
  const username = needAuth(req, res);
  if (!username) return null;
  if (USERS[username].role !== role) {
    sendJson(res, 403, { error: "forbidden" });
    return null;
  }
  return username;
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

function handleListWidgets(req, res, url) {
  const username = needAuth(req, res);
  if (!username) return;
  // The search term is a literal substring match on the caller's
  // own widgets. It can never widen the list to another user.
  const q = url.searchParams.get("q") || "";
  const isAdmin = USERS[username].role === "admin";
  const visible = WIDGETS.filter(
    (w) => (isAdmin || w.owner === username)
      && (w.kind !== "billing" || isAdmin)
      && w.title.includes(q));
  sendJson(res, 200, { widgets: visible });
}

async function handleCreateWidget(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (typeof body.title !== "string" || body.title.trim() === ""
      || body.title.length > 80
      || typeof body.kind !== "string" || body.kind.trim() === "") {
    sendJson(res, 400, { error: "title (1-80) and kind are required" });
    return;
  }
  const widget = { id: "w-" + nextWidget, owner: username,
                   kind: body.kind.trim(), title: body.title.trim() };
  nextWidget += 1;
  WIDGETS.push(widget);
  sendJson(res, 201, widget);
}

function handleGetWidget(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return;
  const widget = WIDGETS.find((w) => w.id === id);
  if (!widget) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  const isAdmin = USERS[username].role === "admin";
  if (widget.owner !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return;
  }
  if (widget.kind === "billing" && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return;
  }
  sendJson(res, 200, widget);
}

function handleAudit(req, res) {
  if (!needRole(req, res, "admin")) return;
  sendJson(res, 200, { audit: AUDIT });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/") {
    sendFile(res, 200, "index.html", "text/html; charset=utf-8");
  } else if (req.method === "GET" && path === "/app.js") {
    sendFile(res, 200, "app.js", "text/javascript; charset=utf-8");
  } else if (req.method === "GET" && path === "/api/widgets") {
    handleListWidgets(req, res, url);
  } else if (req.method === "POST" && path === "/api/widgets") {
    handleCreateWidget(req, res);
  } else if (req.method === "GET" && path.startsWith("/api/widgets/")) {
    handleGetWidget(req, res, path.slice("/api/widgets/".length));
  } else if (req.method === "GET" && path === "/api/audit") {
    handleAudit(req, res);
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

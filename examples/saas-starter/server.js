"use strict";
// saas-starter — a small SaaS backend: login, dashboard, admin
// routes, and orders with ownership checks. Dev-only example:
// short wordy credentials, in-memory data, no real secrets.
// Run: node server.js (PORT, default 37101). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37101);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const ORDERS = [
  { id: "ord-1", owner: "alice", item: "Starter plan" },
  { id: "ord-2", owner: "bob", item: "Pro plan" },
];
let nextOrder = 3;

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

function sendJson(res, status, obj, extraHeaders) {
  const body = JSON.stringify(obj);
  const headers = {
    "Content-Type": "application/json",
    "Content-Length": Buffer.byteLength(body),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
  };
  if (extraHeaders) Object.assign(headers, extraHeaders);
  res.writeHead(status, headers);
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
  const token = tokenFor(body.username);
  sendJson(res, 200, { token }, {
    "Set-Cookie": "session=" + token + "; HttpOnly; SameSite=Lax; Path=/",
  });
}

function handleMe(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  sendJson(res, 200, { username, role: USERS[username].role });
}

function handleDashboard(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  const own = ORDERS.filter((o) => o.owner === username);
  sendJson(res, 200, { username, orders: own.length });
}

function handleAdminUsers(req, res) {
  if (!needRole(req, res, "admin")) return;
  const users = Object.keys(USERS).map((name) => ({
    username: name, role: USERS[name].role,
  }));
  sendJson(res, 200, { users });
}

function handleListOrders(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  const isAdmin = USERS[username].role === "admin";
  const visible = ORDERS.filter(
    (o) => isAdmin || o.owner === username);
  sendJson(res, 200, { orders: visible });
}

async function handleCreateOrder(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (typeof body.item !== "string" || body.item.trim() === ""
      || body.item.length > 120) {
    sendJson(res, 400, { error: "item must be a string of 1-120 chars" });
    return;
  }
  const order = { id: "ord-" + nextOrder, owner: username,
                  item: body.item.trim() };
  nextOrder += 1;
  ORDERS.push(order);
  sendJson(res, 201, order);
}

function handleGetOrder(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return;
  const order = ORDERS.find((o) => o.id === id);
  if (!order) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  const isAdmin = USERS[username].role === "admin";
  if (order.owner !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return;
  }
  sendJson(res, 200, order);
}

function handleSearch(req, res, url) {
  const username = needAuth(req, res);
  if (!username) return;
  // The query is a literal substring match. There is no query
  // language here, so nothing can be injected through it.
  const q = url.searchParams.get("q") || "";
  const results = ORDERS.filter(
    (o) => o.owner === username && o.item.includes(q));
  sendJson(res, 200, { results });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/me") {
    handleMe(req, res);
  } else if (req.method === "GET" && path === "/api/dashboard") {
    handleDashboard(req, res);
  } else if (req.method === "GET" && path === "/api/admin/users") {
    handleAdminUsers(req, res);
  } else if (req.method === "GET" && path === "/api/orders") {
    handleListOrders(req, res);
  } else if (req.method === "POST" && path === "/api/orders") {
    handleCreateOrder(req, res);
  } else if (req.method === "GET" && path.startsWith("/api/orders/")) {
    handleGetOrder(req, res, path.slice("/api/orders/".length));
  } else if (req.method === "GET" && path === "/api/search") {
    handleSearch(req, res, url);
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

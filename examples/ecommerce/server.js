"use strict";
// ecommerce — products, cart checkout, and orders. The total is
// always computed on the server from its own prices; a price or
// total sent by the client is never read. Dev-only example: short
// wordy credentials, in-memory data, no real secrets, no real money.
// Run: node server.js (PORT, default 37103). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37103);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const PRODUCTS = [
  { id: "p1", name: "Canvas backpack", price: 4900 },
  { id: "p2", name: "Steel bottle", price: 1200 },
  { id: "p3", name: "Notebook set", price: 650 },
];

const ORDERS = [
  { id: "ord-1", owner: "alice", items: [{ productId: "p2", qty: 1 }],
    total: 1200 },
];
let nextOrder = 2;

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

function handleListProducts(_req, res) {
  sendJson(res, 200, { products: PRODUCTS });
}

function handleGetProduct(_req, res, id) {
  const product = PRODUCTS.find((p) => p.id === id);
  if (!product) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  sendJson(res, 200, product);
}

async function handleCheckout(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (!Array.isArray(body.items) || body.items.length === 0) {
    sendJson(res, 400, { error: "items must be a non-empty list" });
    return;
  }
  // The total is computed here, from the server's own prices. Any
  // price or total the client sent is never read.
  let total = 0;
  const lines = [];
  for (const line of body.items) {
    const product = PRODUCTS.find((p) => p.id === line.productId);
    if (!product || !Number.isInteger(line.qty) || line.qty < 1
        || line.qty > 10) {
      sendJson(res, 400, { error: "bad item: " + String(line.productId) });
      return;
    }
    total += product.price * line.qty;
    lines.push({ productId: product.id, qty: line.qty });
  }
  const order = { id: "ord-" + nextOrder, owner: username,
                  items: lines, total };
  nextOrder += 1;
  ORDERS.push(order);
  sendJson(res, 201, order);
}

function handleListOrders(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  const isAdmin = USERS[username].role === "admin";
  const visible = ORDERS.filter(
    (o) => isAdmin || o.owner === username);
  sendJson(res, 200, { orders: visible });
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

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/products") {
    handleListProducts(req, res);
  } else if (req.method === "GET" && path.startsWith("/api/products/")) {
    handleGetProduct(req, res, path.slice("/api/products/".length));
  } else if (req.method === "POST" && path === "/api/checkout") {
    handleCheckout(req, res);
  } else if (req.method === "GET" && path === "/api/orders") {
    handleListOrders(req, res);
  } else if (req.method === "GET" && path.startsWith("/api/orders/")) {
    handleGetOrder(req, res, path.slice("/api/orders/".length));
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

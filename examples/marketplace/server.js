"use strict";
// marketplace — listings with a purchase state machine: listed,
// reserved, sold. Only the buyer who reserved can complete, and a
// sold listing cannot be bought again. Dev-only example: short wordy
// credentials, in-memory data, no real secrets, no real money.
// Run: node server.js (PORT, default 37108). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37108);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  carol: { password: "carol-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const LISTINGS = [
  { id: "list-1", seller: "alice", title: "Used bicycle",
    price: 15000, state: "listed", buyer: null },
  { id: "list-2", seller: "bob", title: "Desk lamp",
    price: 900, state: "listed", buyer: null },
];
let nextListing = 3;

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

function handleListListings(_req, res, url) {
  // The search term is a literal substring match on titles.
  const q = url.searchParams.get("search") || "";
  const found = LISTINGS.filter((l) => l.title.includes(q));
  sendJson(res, 200, { listings: found });
}

function handleGetListing(_req, res, id) {
  const listing = LISTINGS.find((l) => l.id === id);
  if (!listing) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  sendJson(res, 200, listing);
}

async function handleCreateListing(req, res) {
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
      || body.title.length > 120
      || !Number.isInteger(body.price) || body.price < 1) {
    sendJson(res, 400, {
      error: "title (1-120) and a positive integer price are required",
    });
    return;
  }
  const listing = { id: "list-" + nextListing, seller: username,
                    title: body.title.trim(), price: body.price,
                    state: "listed", buyer: null };
  nextListing += 1;
  LISTINGS.push(listing);
  sendJson(res, 201, listing);
}

function findOwnedListing(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return null;
  const listing = LISTINGS.find((l) => l.id === id);
  if (!listing) {
    sendJson(res, 404, { error: "not found" });
    return null;
  }
  const isAdmin = USERS[username].role === "admin";
  if (listing.seller !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return null;
  }
  return { username, listing };
}

async function handleUpdateListing(req, res, id) {
  const found = findOwnedListing(req, res, id);
  if (!found) return;
  if (found.listing.state !== "listed") {
    sendJson(res, 409, { error: "only a listed item can change" });
    return;
  }
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (body.title !== undefined
      && (typeof body.title !== "string" || body.title.trim() === ""
          || body.title.length > 120)) {
    sendJson(res, 400, { error: "title must be 1-120 chars" });
    return;
  }
  if (body.price !== undefined
      && (!Number.isInteger(body.price) || body.price < 1)) {
    sendJson(res, 400, { error: "price must be a positive integer" });
    return;
  }
  if (body.title !== undefined) found.listing.title = body.title.trim();
  if (body.price !== undefined) found.listing.price = body.price;
  sendJson(res, 200, found.listing);
}

async function handlePurchase(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return;
  const listing = LISTINGS.find((l) => l.id === id);
  if (!listing) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  if (listing.seller === username) {
    sendJson(res, 403, { error: "the seller cannot buy their own item" });
    return;
  }
  if (listing.state === "listed") {
    listing.state = "reserved";
    listing.buyer = username;
    sendJson(res, 200, listing);
    return;
  }
  if (listing.state === "reserved" && listing.buyer === username) {
    listing.state = "sold";
    sendJson(res, 200, listing);
    return;
  }
  sendJson(res, 409, { error: "this listing cannot be bought now" });
}

function handleListOrders(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  const isAdmin = USERS[username].role === "admin";
  const sold = LISTINGS.filter(
    (l) => l.state === "sold" && (isAdmin || l.buyer === username));
  sendJson(res, 200, { orders: sold });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/listings") {
    handleListListings(req, res, url);
  } else if (req.method === "POST" && path === "/api/listings") {
    handleCreateListing(req, res);
  } else if (path.startsWith("/api/listings/")
             && path.endsWith("/purchase")
             && req.method === "POST") {
    const id = path.slice("/api/listings/".length, -"/purchase".length);
    handlePurchase(req, res, id);
  } else if (path.startsWith("/api/listings/")) {
    const id = path.slice("/api/listings/".length);
    if (req.method === "GET") handleGetListing(req, res, id);
    else if (req.method === "PUT") handleUpdateListing(req, res, id);
    else sendJson(res, 405, { error: "method not allowed" });
  } else if (req.method === "GET" && path === "/api/orders") {
    handleListOrders(req, res);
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

"use strict";
// booking — time slots that cannot be double-booked. A booking
// takes a free slot, and cancelling frees it again. Dev-only
// example: short wordy credentials, in-memory data, no real secrets.
// Run: node server.js (PORT, default 37109). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37109);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const SLOTS = [
  { id: "slot-1", when: "2026-12-05 10:00", taken: false },
  { id: "slot-2", when: "2026-12-05 11:00", taken: false },
  { id: "slot-3", when: "2026-12-05 12:00", taken: false },
];

const BOOKINGS = [];
let nextBooking = 1;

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

function handleListSlots(_req, res) {
  sendJson(res, 200, { slots: SLOTS });
}

async function handleCreateBooking(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  const slot = SLOTS.find((s) => s.id === body.slotId);
  if (!slot) {
    sendJson(res, 400, { error: "unknown slot" });
    return;
  }
  if (slot.taken) {
    sendJson(res, 409, { error: "this slot is already booked" });
    return;
  }
  slot.taken = true;
  const booking = { id: "book-" + nextBooking, owner: username,
                    slotId: slot.id, when: slot.when };
  nextBooking += 1;
  BOOKINGS.push(booking);
  sendJson(res, 201, booking);
}

function handleListBookings(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  const isAdmin = USERS[username].role === "admin";
  const visible = BOOKINGS.filter(
    (b) => isAdmin || b.owner === username);
  sendJson(res, 200, { bookings: visible });
}

function findOwnedBooking(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return null;
  const booking = BOOKINGS.find((b) => b.id === id);
  if (!booking) {
    sendJson(res, 404, { error: "not found" });
    return null;
  }
  const isAdmin = USERS[username].role === "admin";
  if (booking.owner !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return null;
  }
  return { username, booking };
}

function handleGetBooking(req, res, id) {
  const found = findOwnedBooking(req, res, id);
  if (!found) return;
  sendJson(res, 200, found.booking);
}

function handleCancelBooking(req, res, id) {
  const found = findOwnedBooking(req, res, id);
  if (!found) return;
  const index = BOOKINGS.indexOf(found.booking);
  BOOKINGS.splice(index, 1);
  const slot = SLOTS.find((s) => s.id === found.booking.slotId);
  if (slot) slot.taken = false;
  sendJson(res, 200, { cancelled: id });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/slots") {
    handleListSlots(req, res);
  } else if (req.method === "GET" && path === "/api/bookings") {
    handleListBookings(req, res);
  } else if (req.method === "POST" && path === "/api/bookings") {
    handleCreateBooking(req, res);
  } else if (path.startsWith("/api/bookings/")) {
    const id = path.slice("/api/bookings/".length);
    if (req.method === "GET") handleGetBooking(req, res, id);
    else if (req.method === "DELETE") handleCancelBooking(req, res, id);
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

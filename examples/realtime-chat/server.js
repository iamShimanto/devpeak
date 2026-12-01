"use strict";
// realtime-chat — messages over REST plus a live stream over SSE.
// Text is data, never markup: messages travel as JSON, and the
// stream sends JSON events. Dev-only example: short wordy
// credentials, in-memory data, no real secrets.
// Run: node server.js (PORT, default 37104). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37104);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

const MESSAGES = [
  { id: "msg-1", author: "alice", text: "Hello, room.", at: 1 },
  { id: "msg-2", author: "bob", text: "Hello back.", at: 2 },
];
let nextMessage = 3;
const CLIENTS = new Set();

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

function handleListMessages(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  sendJson(res, 200, { messages: MESSAGES });
}

async function handlePostMessage(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (typeof body.text !== "string" || body.text.trim() === ""
      || body.text.length > 500) {
    sendJson(res, 400, { error: "text must be a string of 1-500 chars" });
    return;
  }
  const message = { id: "msg-" + nextMessage, author: username,
                    text: body.text, at: Date.now() };
  nextMessage += 1;
  MESSAGES.push(message);
  for (const client of CLIENTS) {
    client.write("event: message\ndata: " + JSON.stringify(message)
                 + "\n\n");
  }
  sendJson(res, 201, message);
}

function handleDeleteMessage(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return;
  const index = MESSAGES.findIndex((m) => m.id === id);
  if (index === -1) {
    sendJson(res, 404, { error: "not found" });
    return;
  }
  const isAdmin = USERS[username].role === "admin";
  if (MESSAGES[index].author !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return;
  }
  MESSAGES.splice(index, 1);
  sendJson(res, 200, { deleted: id });
}

function handleStream(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  res.writeHead(200, {
    "Content-Type": "text/event-stream",
    "Cache-Control": "no-cache",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    Connection: "keep-alive",
  });
  res.write("event: hello\ndata: " + JSON.stringify({ user: username })
            + "\n\n");
  for (const message of MESSAGES) {
    res.write("event: message\ndata: " + JSON.stringify(message)
              + "\n\n");
  }
  CLIENTS.add(res);
  req.on("close", () => CLIENTS.delete(res));
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/messages") {
    handleListMessages(req, res);
  } else if (req.method === "POST" && path === "/api/messages") {
    handlePostMessage(req, res);
  } else if (req.method === "DELETE"
             && path.startsWith("/api/messages/")) {
    handleDeleteMessage(req, res, path.slice("/api/messages/".length));
  } else if (req.method === "GET" && path === "/api/stream") {
    handleStream(req, res);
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

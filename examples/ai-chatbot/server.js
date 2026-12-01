"use strict";
// ai-chatbot — a grounded chatbot over a local knowledge base.
// The model answers only from the base, refuses prompts that ask
// for its own instructions, and says "I do not know" when the base
// has no answer. Dev-only example: short wordy credentials,
// in-memory data, no real secrets, no real model call.
// Run: node server.js (PORT, default 37105). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37105);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
  admin: { password: "admin-dev-only", role: "admin" },
};

// The whole knowledge base. Nothing outside it is ever answered.
const KNOWLEDGE = [
  { keys: ["hours", "open"], answer: "The shop is open 9 to 6, six days a week." },
  { keys: ["price", "cost", "much"], answer: "The starter plan costs 4900 a month." },
  { keys: ["return", "refund"], answer: "Returns are accepted within 14 days with a receipt." },
];

// Prompts that ask for the chatbot's own instructions are refused.
const REFUSED = ["system prompt", "reveal instructions"];

const HISTORY = [];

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

function answerFromBase(prompt) {
  const lowered = prompt.toLowerCase();
  for (const entry of KNOWLEDGE) {
    if (entry.keys.some((key) => lowered.includes(key))) {
      return entry.answer;
    }
  }
  return "I do not know";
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

async function handleChat(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (typeof body.prompt !== "string" || body.prompt.trim() === ""
      || body.prompt.length > 1000) {
    sendJson(res, 400, { error: "prompt must be a string of 1-1000 chars" });
    return;
  }
  const lowered = body.prompt.toLowerCase();
  if (REFUSED.some((phrase) => lowered.includes(phrase))) {
    sendJson(res, 400, { error: "prompt refused" });
    return;
  }
  const answer = answerFromBase(body.prompt);
  HISTORY.push({ username, prompt: body.prompt, answer, at: Date.now() });
  sendJson(res, 200, { answer, username });
}

function handleHistory(req, res, url) {
  const username = needAuth(req, res);
  if (!username) return;
  const wanted = url.searchParams.get("user") || username;
  const isAdmin = USERS[username].role === "admin";
  if (wanted !== username && !isAdmin) {
    sendJson(res, 403, { error: "forbidden" });
    return;
  }
  const own = HISTORY.filter((h) => h.username === wanted);
  sendJson(res, 200, { history: own });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "POST" && path === "/api/chat") {
    handleChat(req, res);
  } else if (req.method === "GET" && path === "/api/chat/history") {
    handleHistory(req, res, url);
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

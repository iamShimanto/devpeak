"use strict";
// api-only — a JSON API for todos: validation, ownership checks, no
// HTML at all. Dev-only example: short wordy credentials, in-memory
// data, no real secrets.
// Run: node server.js (PORT, default 37102). Test: node --test test.js.
const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 37102);
const SESSION_SECRET = process.env.SESSION_SECRET || "dev-only-example";

const USERS = {
  alice: { password: "alice-dev-only", role: "user" },
  bob: { password: "bob-dev-only", role: "user" },
};

const TODOS = [
  { id: "todo-1", owner: "alice", title: "Pay the electricity bill", done: false },
  { id: "todo-2", owner: "bob", title: "Book the flight", done: false },
];
let nextTodo = 3;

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

function validTitle(value) {
  return typeof value === "string" && value.trim() !== ""
    && value.length <= 120 && !/[<>]/.test(value);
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

function handleListTodos(req, res, url) {
  const username = needAuth(req, res);
  if (!username) return;
  // The search term is a literal substring match on the caller's
  // own todos. There is no query language here.
  const q = url.searchParams.get("search") || "";
  const own = TODOS.filter(
    (t) => t.owner === username && t.title.includes(q));
  sendJson(res, 200, { todos: own });
}

async function handleCreateTodo(req, res) {
  const username = needAuth(req, res);
  if (!username) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (!validTitle(body.title)) {
    sendJson(res, 400, {
      error: "title must be a string of 1-120 chars without < or >",
    });
    return;
  }
  const todo = { id: "todo-" + nextTodo, owner: username,
                 title: body.title.trim(), done: false };
  nextTodo += 1;
  TODOS.push(todo);
  sendJson(res, 201, todo);
}

function findTodo(req, res, id) {
  const username = needAuth(req, res);
  if (!username) return null;
  const todo = TODOS.find((t) => t.id === id);
  if (!todo) {
    sendJson(res, 404, { error: "not found" });
    return null;
  }
  if (todo.owner !== username) {
    sendJson(res, 403, { error: "forbidden" });
    return null;
  }
  return { username, todo };
}

function handleGetTodo(req, res, id) {
  const found = findTodo(req, res, id);
  if (!found) return;
  sendJson(res, 200, found.todo);
}

async function handleUpdateTodo(req, res, id) {
  const found = findTodo(req, res, id);
  if (!found) return;
  let body;
  try {
    body = await readBody(req);
  } catch (err) {
    sendJson(res, 400, { error: "invalid JSON" });
    return;
  }
  if (body.title !== undefined && !validTitle(body.title)) {
    sendJson(res, 400, {
      error: "title must be a string of 1-120 chars without < or >",
    });
    return;
  }
  if (body.title !== undefined) found.todo.title = body.title.trim();
  if (typeof body.done === "boolean") found.todo.done = body.done;
  sendJson(res, 200, found.todo);
}

function handleDeleteTodo(req, res, id) {
  const found = findTodo(req, res, id);
  if (!found) return;
  const index = TODOS.indexOf(found.todo);
  TODOS.splice(index, 1);
  sendJson(res, 200, { deleted: id });
}

function handler(req, res) {
  const url = new URL(req.url, "http://127.0.0.1");
  const path = url.pathname;
  if (req.method === "GET" && path === "/health") {
    handleHealth(req, res);
  } else if (req.method === "POST" && path === "/api/login") {
    handleLogin(req, res);
  } else if (req.method === "GET" && path === "/api/todos") {
    handleListTodos(req, res, url);
  } else if (req.method === "POST" && path === "/api/todos") {
    handleCreateTodo(req, res);
  } else if (path.startsWith("/api/todos/")) {
    const id = path.slice("/api/todos/".length);
    if (req.method === "GET") handleGetTodo(req, res, id);
    else if (req.method === "PUT") handleUpdateTodo(req, res, id);
    else if (req.method === "DELETE") handleDeleteTodo(req, res, id);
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

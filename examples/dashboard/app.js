"use strict";
// Dashboard frontend. The token lives in memory only — never in
// storage — and widgets render with textContent, never as markup.
let token = null;

const form = document.getElementById("login-form");
const status = document.getElementById("status");
const list = document.getElementById("widgets");

async function loadWidgets() {
  const res = await fetch("/api/widgets", {
    headers: { Authorization: "Bearer " + token },
  });
  if (!res.ok) {
    status.textContent = "Could not load widgets.";
    return;
  }
  const data = await res.json();
  list.replaceChildren();
  for (const widget of data.widgets) {
    const item = document.createElement("li");
    item.textContent = widget.title + " (" + widget.kind + ")";
    list.appendChild(item);
  }
  status.textContent = "Loaded " + data.widgets.length + " widget(s).";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  const res = await fetch("/api/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  if (!res.ok) {
    status.textContent = "Sign-in failed.";
    return;
  }
  const data = await res.json();
  token = data.token;
  status.textContent = "Signed in.";
  await loadWidgets();
});

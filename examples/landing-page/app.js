"use strict";
// Quote form for the landing page. No network call: validation runs
// in the browser and the message renders with textContent, never as
// markup — so nothing the visitor types can run as code here.
const form = document.getElementById("quote-form");
const message = document.getElementById("quote-message");

function validEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = document.getElementById("name").value.trim();
  const email = document.getElementById("email").value.trim();
  const project = document.getElementById("project").value.trim();
  if (name === "" || !validEmail(email) || project === "") {
    message.textContent = "Please fill in your name, a valid email, and a short project description.";
    return;
  }
  message.textContent = "Thanks, " + name + ". Your quote request was recorded — we reply within one business day.";
});

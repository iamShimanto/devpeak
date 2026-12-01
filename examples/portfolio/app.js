"use strict";
// Portfolio: no interaction beyond the links. This file exists so
// the page has a script slot that stays honest — it only reports
// that the page loaded, and it writes with textContent.
const notice = document.createElement("p");
notice.textContent = "Portfolio loaded.";
document.querySelector("main").appendChild(notice);

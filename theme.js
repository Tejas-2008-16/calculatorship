(function () {
"use strict";
function loadDeferredScripts() {
var scripts = document.querySelectorAll('script[type="text/plain"][data-src]');
scripts.forEach(function (s) {
if (s.getAttribute("data-loaded") === "true") return;
var ns = document.createElement("script");
ns.async = true;
if (s.hasAttribute("crossorigin")) ns.crossOrigin = s.getAttribute("crossorigin") || "anonymous";
ns.src = s.getAttribute("data-src");
s.setAttribute("data-loaded", "true");
document.head.appendChild(ns);
});
}
function initCookieConsent() {
var banner = document.getElementById("cs-cookie-banner");
var acceptBtn = document.getElementById("cs-accept-cookies");
var declineBtn = document.getElementById("cs-decline-cookies");
var consent = null;
try { consent = localStorage.getItem("cookieConsent"); } catch (e) {}
function showBanner(show) {
if (banner) banner.classList.toggle("is-visible", show);
document.body.classList.toggle("has-cookie-banner", show && !!banner);
}
if (consent === "accepted") {
loadDeferredScripts();
showBanner(false);
} else if (consent === "declined") {
showBanner(false);
} else {
showBanner(true);
}
if (acceptBtn) {
acceptBtn.addEventListener("click", function () {
try { localStorage.setItem("cookieConsent", "accepted"); } catch (e) {}
loadDeferredScripts();
showBanner(false);
});
}
if (declineBtn) {
declineBtn.addEventListener("click", function () {
try { localStorage.setItem("cookieConsent", "declined"); } catch (e) {}
showBanner(false);
});
}
}
function syncBrandLogos(isDark) {
var targetSrc = isDark ? "/logo-dark.svg" : "/logo-light.svg";
document.querySelectorAll(".brand img, .site-footer .footer-brand img").forEach(function (img) {
var cur = img.getAttribute("src") || "";
if (cur.indexOf("logo") !== -1) {
img.setAttribute("src", targetSrc);
}
});
var themeMeta = document.querySelector('meta[name="theme-color"]');
if (themeMeta) {
themeMeta.setAttribute("content", isDark ? "#050C14" : "#0B2545");
}
}
function initThemeToggle() {
var saved = "light";
try { saved = localStorage.getItem("csTheme") || "light"; } catch (e) {}
var isDarkInit = saved === "dark";
document.documentElement.setAttribute("data-theme", isDarkInit ? "dark" : "light");
syncBrandLogos(isDarkInit);
var btn = document.getElementById("cs-theme-toggle");
if (!btn) return;
function syncBtn() {
var dark = document.documentElement.getAttribute("data-theme") === "dark";
btn.setAttribute("aria-pressed", dark ? "true" : "false");
btn.textContent = dark ? "Light" : "Dark";
syncBrandLogos(dark);
}
syncBtn();
btn.addEventListener("click", function () {
var cur = document.documentElement.getAttribute("data-theme") === "dark";
var next = cur ? "light" : "dark";
document.documentElement.setAttribute("data-theme", next);
try { localStorage.setItem("csTheme", next); } catch (e) {}
syncBtn();
});
}
function initNavigation() {
var toggle = document.getElementById("nav-toggle");
var nav = document.querySelector(".main-nav");
function closeDropdowns(restoreFocusEl) {
document.querySelectorAll(".nav-dropdown.is-open").forEach(function (dd) {
dd.classList.remove("is-open");
var btn = dd.querySelector(".nav-dropdown-toggle");
if (btn) btn.setAttribute("aria-expanded", "false");
});
if (restoreFocusEl && typeof restoreFocusEl.focus === "function") {
restoreFocusEl.focus();
}
}
if (toggle && nav) {
toggle.addEventListener("click", function () {
var open = nav.classList.toggle("is-open");
toggle.setAttribute("aria-expanded", open ? "true" : "false");
document.body.classList.toggle("nav-open", open);
});
}
document.querySelectorAll(".nav-dropdown-toggle").forEach(function (ddBtn) {
ddBtn.addEventListener("click", function (e) {
if (ddBtn.tagName === "BUTTON" || window.innerWidth <= 960) {
e.preventDefault();
var parent = ddBtn.closest(".nav-dropdown");
if (!parent) return;
var willOpen = !parent.classList.contains("is-open");
closeDropdowns(null);
if (willOpen) {
parent.classList.add("is-open");
ddBtn.setAttribute("aria-expanded", "true");
}
}
});
});
document.addEventListener("click", function (e) {
if (!e.target.closest(".nav-dropdown")) {
closeDropdowns(null);
}
});
document.addEventListener("keydown", function (e) {
if (e.key === "Escape") {
var activeDd = document.activeElement && document.activeElement.closest(".nav-dropdown.is-open");
if (activeDd) {
closeDropdowns(activeDd.querySelector(".nav-dropdown-toggle"));
return;
}
if (nav && nav.classList.contains("is-open") && toggle) {
nav.classList.remove("is-open");
toggle.setAttribute("aria-expanded", "false");
document.body.classList.remove("nav-open");
toggle.focus();
}
}
});
var path = (window.location.pathname || "/").replace(/\.html$/, "");
if (path !== "/" && path.endsWith("/")) path = path.slice(0, -1);
document.querySelectorAll(".main-nav a[href]").forEach(function (lnk) {
var href = lnk.getAttribute("href");
if (href === path) {
lnk.setAttribute("aria-current", "page");
if (lnk.parentElement && lnk.parentElement.classList.contains("main-nav")) {
lnk.classList.add("active");
}
}
});
}
function findPairedSlider(numInput) {
var id = numInput.id || "";
var grp = numInput.closest(".calc-field-group") || (numInput.parentElement && numInput.parentElement.parentElement);
if (grp) {
var localSlider = grp.querySelector('input[type="range"]');
if (localSlider) return localSlider;
}
if (id.endsWith("-num")) {
return document.getElementById(id.slice(0, -4));
}
if (id) {
return document.getElementById(id + "-slider");
}
return null;
}
function initRangeTracks() {
function syncSlider(rng) {
if (!rng) return;
var min = parseFloat(rng.min || "0");
var max = parseFloat(rng.max || "100");
var val = parseFloat(rng.value || "0");
var pct = max > min ? Math.max(0, Math.min(100, ((val - min) / (max - min)) * 100)) : 0;
rng.style.setProperty("--range-pct", pct.toFixed(2) + "%");
}
var sliders = document.querySelectorAll('input[type="range"]');
sliders.forEach(function (rng) {
syncSlider(rng);
rng.addEventListener("input", function () { syncSlider(rng); });
rng.addEventListener("change", function () { syncSlider(rng); });
});
document.querySelectorAll('.calc-input-box input[type="number"], .calc-inputs input[type="number"]').forEach(function (num) {
var paired = findPairedSlider(num);
num.addEventListener("input", function () {
if (paired) {
requestAnimationFrame(function () { syncSlider(paired); });
} else {
requestAnimationFrame(function () { sliders.forEach(syncSlider); });
}
});
});
var presets = [
{ id: "monthly-investment-num", items: [[5000, "\u20b95,000"], [10000, "\u20b910,000"], [25000, "\u20b925,000"], [50000, "\u20b950,000"]] },
{ id: "fd-principal-num", items: [[100000, "\u20b91L"], [500000, "\u20b95L"], [1000000, "\u20b910L"], [2500000, "\u20b925L"]] },
{ id: "cfd-amount", items: [[100000, "\u20b91L"], [400000, "\u20b94L"], [1000000, "\u20b910L"], [2500000, "\u20b925L"]] },
{ id: "annual-salary-num", items: [[1000000, "\u20b910L"], [1275000, "\u20b912.75L"], [1500000, "\u20b915L"], [2400000, "\u20b924L"]] },
{ id: "emi-principal-num", items: [[2500000, "\u20b925L"], [5000000, "\u20b950L"], [7500000, "\u20b975L"], [10000000, "\u20b91Cr"]] },
{ id: "lumpsum-amount-num", items: [[100000, "\u20b91L"], [500000, "\u20b95L"], [1000000, "\u20b910L"], [2500000, "\u20b925L"]] },
{ id: "monthly-income-num", items: [[35000, "\u20b935,000"], [50000, "\u20b950,000"], [75000, "\u20b975,000"], [150000, "\u20b91.5L"]] },
{ id: "swp-corpus-num", items: [[2500000, "\u20b925L"], [5000000, "\u20b950L"], [10000000, "\u20b91Cr"], [20000000, "\u20b92Cr"]] },
{ id: "ppf-deposit-num", items: [[50000, "\u20b950,000"], [100000, "\u20b91L"], [150000, "\u20b91.5L"]] }
];
presets.forEach(function (cfg) {
var inp = document.getElementById(cfg.id);
if (!inp) return;
var grp = inp.closest(".calc-field-group");
if (!grp) return;
var existing = grp.querySelector(".calc-preset-strip");
var pairedSlider = findPairedSlider(inp);
if (existing) {
existing.querySelectorAll(".calc-preset-chip[data-value]").forEach(function (chip) {
chip.addEventListener("click", function () {
inp.value = chip.getAttribute("data-value");
inp.dispatchEvent(new Event("input", { bubbles: true }));
inp.dispatchEvent(new Event("change", { bubbles: true }));
existing.querySelectorAll(".calc-preset-chip").forEach(function (c) { c.classList.remove("is-selected"); });
chip.classList.add("is-selected");
if (pairedSlider) requestAnimationFrame(function () { syncSlider(pairedSlider); });
});
});
return;
}
var strip = document.createElement("div");
strip.className = "calc-preset-strip";
cfg.items.forEach(function (pair) {
var chip = document.createElement("button");
chip.type = "button";
chip.className = "calc-preset-chip";
chip.setAttribute("data-value", String(pair[0]));
chip.textContent = pair[1];
if (String(inp.value) === String(pair[0])) chip.classList.add("is-selected");
chip.addEventListener("click", function () {
inp.value = String(pair[0]);
inp.dispatchEvent(new Event("input", { bubbles: true }));
inp.dispatchEvent(new Event("change", { bubbles: true }));
strip.querySelectorAll(".calc-preset-chip").forEach(function (c) { c.classList.remove("is-selected"); });
chip.classList.add("is-selected");
if (pairedSlider) requestAnimationFrame(function () { syncSlider(pairedSlider); });
});
strip.appendChild(chip);
});
var hdr = grp.querySelector(".calc-field-header");
if (hdr) hdr.parentNode.insertBefore(strip, hdr.nextSibling);
});
}
function initGlobalSearch() {
var openBtn = document.getElementById("cs-open-search");
if (!openBtn) return;
var modal = null;
var dialog = null;
var inputEl = null;
var resultsEl = null;
var indexCache = null;
var lastFocused = null;
function getFocusableInsideModal() {
if (!dialog) return [];
return Array.prototype.slice.call(
dialog.querySelectorAll('a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])')
);
}
function buildModal() {
modal = document.createElement("div");
modal.className = "cs-search-modal";
modal.setAttribute("role", "dialog");
modal.setAttribute("aria-modal", "true");
modal.setAttribute("aria-label", "Search calculators and guides");
modal.innerHTML =
'<div class="cs-search-dialog">' +
'<div class="cs-search-bar">' +
'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><path d="m21 21-4.35-4.35"></path></svg>' +
'<input class="cs-search-input" type="search" placeholder="Search SIP, SGB, FD, Section 80C, Income Tax..." aria-label="Search calculators and guides">' +
'<button type="button" class="cs-search-close" aria-label="Close search">Esc</button>' +
'</div>' +
'<div class="cs-search-results"></div>' +
'</div>';
document.body.appendChild(modal);
dialog = modal.querySelector(".cs-search-dialog");
inputEl = modal.querySelector(".cs-search-input");
resultsEl = modal.querySelector(".cs-search-results");
modal.addEventListener("click", function (e) { if (e.target === modal) closeModal(); });
modal.querySelector(".cs-search-close").addEventListener("click", closeModal);
inputEl.addEventListener("input", function () { renderResults(inputEl.value); });
modal.addEventListener("keydown", function (e) {
if (e.key !== "Tab") return;
var focusables = getFocusableInsideModal();
if (focusables.length === 0) return;
var first = focusables[0];
var last = focusables[focusables.length - 1];
if (e.shiftKey && document.activeElement === first) {
e.preventDefault();
last.focus();
} else if (!e.shiftKey && document.activeElement === last) {
e.preventDefault();
first.focus();
}
});
}
function escapeHtml(s) {
return String(s).replace(/[&<>"']/g, function (ch) {
return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
});
}
function renderResults(q) {
if (!resultsEl || !indexCache) return;
var term = (q || "").trim().toLowerCase();
var matches = indexCache.filter(function (doc) {
if (!term) return doc.url === "/" || doc.url.indexOf("calculator") !== -1;
var hay = (doc.title + " " + doc.category + " " + (doc.description || "") + " " + doc.url).toLowerCase();
return hay.indexOf(term) !== -1;
}).slice(0, 10);
if (matches.length === 0) {
resultsEl.innerHTML = '<div class="cs-search-empty">No matching calculators or guides found. Try "SIP", "FD", "80C", or "EMI".</div>';
return;
}
resultsEl.innerHTML = matches.map(function (m) {
return '<a class="cs-search-item" href="' + escapeHtml(m.url) + '">' +
'<span class="cs-search-title">' + escapeHtml(m.title) + '</span>' +
'<span class="cs-search-meta">' + escapeHtml(m.category) + ' | ' + escapeHtml(m.url) + '</span>' +
'</a>';
}).join("");
}
function openModal() {
lastFocused = document.activeElement;
if (!modal) buildModal();
modal.classList.add("is-open");
document.body.classList.add("modal-open");
setTimeout(function () { if (inputEl) inputEl.focus(); }, 20);
if (!indexCache) {
fetch("/search-index.json").then(function (r) { return r.json(); }).then(function (data) {
indexCache = data;
renderResults(inputEl ? inputEl.value : "");
}).catch(function () {
if (resultsEl) resultsEl.innerHTML = '<div class="cs-search-empty">Search index unavailable offline. Browse <a href="/calculators">Calculators</a> or <a href="/sitemap">Sitemap</a>.</div>';
});
} else {
renderResults(inputEl ? inputEl.value : "");
}
}
function closeModal() {
if (modal) modal.classList.remove("is-open");
document.body.classList.remove("modal-open");
if (lastFocused && typeof lastFocused.focus === "function") {
lastFocused.focus();
} else {
openBtn.focus();
}
}
openBtn.addEventListener("click", openModal);
document.addEventListener("keydown", function (e) {
if (e.key === "Escape" && modal && modal.classList.contains("is-open")) {
e.preventDefault();
closeModal();
} else if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey) {
var tag = (document.activeElement && document.activeElement.tagName || "").toLowerCase();
if (tag !== "input" && tag !== "textarea" && tag !== "select") {
e.preventDefault();
openModal();
}
}
});
}
function initReadingUX() {
var prog = document.getElementById("reading-progress") || document.getElementById("readProgress");
var topBtn = document.getElementById("back-to-top");
window.addEventListener("scroll", function () {
var y = window.scrollY || window.pageYOffset || 0;
if (prog) {
var docH = document.documentElement.scrollHeight - window.innerHeight;
prog.style.width = docH > 0 ? Math.min(100, (y / docH) * 100) + "%" : "0%";
}
if (topBtn) {
if (y > 400) topBtn.classList.add("visible");
else topBtn.classList.remove("visible");
}
}, { passive: true });
if (topBtn) {
topBtn.addEventListener("click", function () {
var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
window.scrollTo({ top: 0, behavior: reduced ? "auto" : "smooth" });
});
}
document.querySelectorAll("main table").forEach(function (tbl) {
if (!tbl.closest(".table-wrapper, .table-responsive")) {
var wrap = document.createElement("div");
wrap.className = "table-wrapper";
tbl.parentNode.insertBefore(wrap, tbl);
wrap.appendChild(tbl);
}
});
}
function extractResultSummaryText(summaryContainer) {
var parts = [document.title.split("|")[0].trim()];
var rows = summaryContainer.querySelectorAll(".result-row");
if (rows.length > 0) {
rows.forEach(function (r) {
var lbl = (r.querySelector(".result-label") || {}).textContent;
var val = (r.querySelector(".result-val") || {}).textContent;
if (lbl && val) parts.push(lbl.trim() + ": " + val.trim());
});
} else {
summaryContainer.querySelectorAll('[id^="res-"]').forEach(function (valEl) {
var row = valEl.parentElement;
if (!row) return;
var spans = row.querySelectorAll("span");
var lbl = spans.length >= 2 ? spans[0].textContent : "";
var val = valEl.textContent || "";
if (lbl && val) parts.push(lbl.trim() + ": " + val.trim());
});
}
parts.push("URL: " + window.location.href);
return parts.join("\n");
}
function initShareResult() {
var summary = document.querySelector(".calc-summary-card, .calc-results");
if (!summary) return;
var existingCopy = summary.querySelector(".cs-share-btn");
var status = summary.querySelector(".cs-copy-status");
if (existingCopy) {
existingCopy.addEventListener("click", function () {
var text = extractResultSummaryText(summary);
if (navigator.clipboard && navigator.clipboard.writeText && status) {
navigator.clipboard.writeText(text).then(function () {
status.textContent = "Copied to clipboard";
setTimeout(function () { status.textContent = ""; }, 2500);
}).catch(function () {
status.textContent = "Summary ready";
});
}
});
var existingPrint = summary.querySelector(".cs-print-btn");
if (existingPrint) {
existingPrint.addEventListener("click", function () { window.print(); });
}
return;
}
var row = document.createElement("div");
row.className = "calc-actions-row";
var copyBtn = document.createElement("button");
copyBtn.type = "button";
copyBtn.className = "cs-share-btn";
copyBtn.textContent = "Copy result summary";
var printBtn = document.createElement("button");
printBtn.type = "button";
printBtn.className = "cs-print-btn";
printBtn.textContent = "Print / Save PDF";
status = document.createElement("span");
status.className = "cs-copy-status";
status.setAttribute("role", "status");
status.setAttribute("aria-live", "polite");
copyBtn.addEventListener("click", function () {
var text = extractResultSummaryText(summary);
if (navigator.clipboard && navigator.clipboard.writeText) {
navigator.clipboard.writeText(text).then(function () {
status.textContent = "Copied to clipboard";
setTimeout(function () { status.textContent = ""; }, 2500);
}).catch(function () {
status.textContent = "Summary ready";
});
}
});
printBtn.addEventListener("click", function () {
window.print();
});
row.appendChild(copyBtn);
row.appendChild(printBtn);
row.appendChild(status);
var disc = summary.querySelector(".calc-result-disclaimer, .calc-estimate-note");
if (disc) disc.parentNode.insertBefore(row, disc);
else summary.appendChild(row);
}
function initDirectoryFilters() {
var blogBar = document.getElementById("categoryFilterBar");
var blogGrid = document.getElementById("articlesGrid");
var blogSearch = document.getElementById("blog-search-input");
var activeCat = "All";
if (blogGrid) {
var visibleEl = document.getElementById("visibleCount");
function applyBlogFilter() {
var q = blogSearch ? blogSearch.value.trim().toLowerCase() : "";
var shown = 0;
blogGrid.querySelectorAll(".article-card-item").forEach(function (card) {
var c = card.getAttribute("data-category");
var txt = (card.textContent || "").toLowerCase();
var catOk = !activeCat || activeCat === "All" || c === activeCat;
var qOk = !q || txt.indexOf(q) !== -1;
var show = catOk && qOk;
card.style.display = show ? "" : "none";
if (show) shown++;
});
if (visibleEl) visibleEl.textContent = String(shown);
}
if (blogBar) {
blogBar.addEventListener("click", function (e) {
var btn = e.target.closest(".filter-pill-btn");
if (!btn) return;
blogBar.querySelectorAll(".filter-pill-btn").forEach(function (b) { b.classList.remove("active"); });
btn.classList.add("active");
activeCat = btn.getAttribute("data-category") || "All";
applyBlogFilter();
});
}
if (blogSearch) blogSearch.addEventListener("input", applyBlogFilter);
}
var calcSearch = document.getElementById("calc-search-input");
if (calcSearch) {
calcSearch.addEventListener("input", function () {
var q = calcSearch.value.trim().toLowerCase();
document.querySelectorAll("main .hub-section").forEach(function (sec) {
var visibleCards = 0;
sec.querySelectorAll(".hub-card").forEach(function (card) {
var match = !q || (card.textContent || "").toLowerCase().indexOf(q) !== -1;
card.style.display = match ? "" : "none";
if (match) visibleCards++;
});
sec.style.display = visibleCards > 0 ? "" : "none";
});
});
}
}
function initCalculatorInputGuards() {
var numInputs = document.querySelectorAll('.calc-card input[type="number"], .calc-inputs input[type="number"], .calc-box input[type="number"]');
numInputs.forEach(function (inp) {
var minAttr = inp.getAttribute("min");
var maxAttr = inp.getAttribute("max");
if (minAttr === null && maxAttr === null) return;
var minVal = minAttr !== null ? parseFloat(minAttr) : -Infinity;
var maxVal = maxAttr !== null ? parseFloat(maxAttr) : Infinity;
var box = inp.closest(".calc-input-box") || inp;
var grp = inp.closest(".calc-field-group") || (inp.parentElement && inp.parentElement.parentElement);
if (!grp) return;
var errEl = grp.querySelector('.calc-field-error[data-for="' + inp.id + '"]');
if (!errEl) {
errEl = document.createElement("div");
errEl.className = "calc-field-error";
errEl.setAttribute("data-for", inp.id || "");
errEl.setAttribute("role", "status");
errEl.setAttribute("aria-live", "polite");
grp.appendChild(errEl);
}
function validate(clampOnBlur) {
var raw = String(inp.value || "").trim();
var num = parseFloat(raw);
if (raw === "" || isNaN(num)) {
box.classList.add("is-invalid");
inp.setAttribute("aria-invalid", "true");
errEl.textContent = "Enter a number between " + minVal.toLocaleString("en-IN") + " and " + maxVal.toLocaleString("en-IN") + ".";
if (clampOnBlur) {
inp.value = String(isFinite(minVal) ? minVal : 0);
box.classList.remove("is-invalid");
inp.removeAttribute("aria-invalid");
errEl.textContent = "";
inp.dispatchEvent(new Event("input", { bubbles: true }));
}
return;
}
if (num < minVal || num > maxVal) {
box.classList.add("is-invalid");
inp.setAttribute("aria-invalid", "true");
errEl.textContent = "Allowed range: " + minVal.toLocaleString("en-IN") + " to " + maxVal.toLocaleString("en-IN") + ".";
if (clampOnBlur) {
inp.value = String(Math.min(maxVal, Math.max(minVal, num)));
box.classList.remove("is-invalid");
inp.removeAttribute("aria-invalid");
errEl.textContent = "";
inp.dispatchEvent(new Event("input", { bubbles: true }));
}
} else {
box.classList.remove("is-invalid");
inp.removeAttribute("aria-invalid");
errEl.textContent = "";
}
}
inp.addEventListener("input", function () { validate(false); });
inp.addEventListener("blur", function () { validate(true); });
});
}
document.addEventListener("DOMContentLoaded", function () {
initThemeToggle();
initCookieConsent();
initNavigation();
initRangeTracks();
initCalculatorInputGuards();
initGlobalSearch();
initReadingUX();
initShareResult();
initDirectoryFilters();
});
})();

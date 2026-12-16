/* follow prompt + followed state, shared by every page */
(function(){
"use strict";
var KEY = "fl-followed", AT = "fl-follow-at", HANDLE = "heybhumi_";
var root = document.documentElement;
function followed(){ try { return localStorage.getItem(KEY) === "1"; } catch(e){ return root.classList.contains("fl-followed"); } }
function mark(){ try { localStorage.setItem(KEY, "1"); sessionStorage.removeItem(AT); } catch(e){} }

/* every follow link shows the followed state once the visitor has followed */
function paint(){
  var done = followed();
  Array.prototype.forEach.call(document.querySelectorAll("[data-follow]"), function(a){
    if (!a.hasAttribute("data-orig")) a.setAttribute("data-orig", a.innerHTML);
    if (a.hasAttribute("data-pop-follow")) {
      if (done) { a.classList.add("is-followed"); a.innerHTML = "&#10003; Followed @" + HANDLE; }
      return;
    }
    if (done) {
      a.classList.add("is-followed");
      a.innerHTML = a.classList.contains("follow-top") ? "&#10003; Following" : "&#10003; Following @" + HANDLE;
    } else if (a.classList.contains("is-followed")) {
      a.classList.remove("is-followed"); a.innerHTML = a.getAttribute("data-orig");
    }
  });
  root.classList.toggle("fl-followed", done);
}
paint();
if (window.MutationObserver) new MutationObserver(function(){ if (document.querySelector("[data-follow]:not([data-orig])")) paint(); }).observe(document.body, {childList:true, subtree:true});

var pop = document.getElementById("fpop");
var lastFocus = null;
function show(){
  if (!pop || followed()) { root.classList.remove("fl-wall"); return; }
  if (/bot|crawl|spider|preview|facebookexternalhit|twitter|slack|discord|telegram|whatsapp/i.test(navigator.userAgent)) { root.classList.remove("fl-wall"); return; }
  lastFocus = document.activeElement;
  pop.hidden = false;
  root.classList.add("fl-wall");
  try { if (sessionStorage.getItem(AT)) pop.querySelector("[data-fpop-wait]").hidden = false; } catch(e){}
  setTimeout(function(){ var b = pop.querySelector("[data-pop-follow]"); if (b) b.focus({preventScroll:true}); }, 60);
}
function hide(){
  if (!pop) return;
  pop.hidden = true;
  root.classList.remove("fl-wall");
  if (lastFocus && document.contains(lastFocus) && lastFocus.focus) lastFocus.focus({preventScroll:true});
}
function finish(){
  mark(); paint();
  if (pop && !pop.hidden) {
    var go = pop.querySelector("[data-pop-follow]");
    go.innerHTML = "&#10003; Followed @" + HANDLE; go.classList.add("is-followed");
    pop.querySelector("[data-fpop-ok]").hidden = false;
    pop.querySelector("[data-fpop-err]").hidden = true;
    pop.querySelector("[data-fpop-wait]").hidden = true;
    pop.querySelector("[data-followed-check]").hidden = true;
    setTimeout(hide, 1800);
  }
}
show();

document.addEventListener("click", function(e){
  var t = e.target.closest("a, button"); if (!t) return;
  if (t.hasAttribute("data-pop-follow")) {
    /* main follow button: opens X in a new tab, then the click counts as followed */
    try { sessionStorage.setItem(AT, String(Date.now())); } catch(err){}
    finish();
    return;
  }
  if (t.hasAttribute("data-followed-check")) {
    var at = 0; try { at = +sessionStorage.getItem(AT) || 0; } catch(err){}
    var err = pop.querySelector("[data-fpop-err]");
    if (!at) {
      err.textContent = "Tap \"Follow @" + HANDLE + " on X\" first, follow on X, then come back here.";
      err.hidden = false; return;
    }
    finish(); return;
  }
  if (t.hasAttribute("data-follow")) {
    /* header, hero, footer and model follow buttons also count */
    mark(); setTimeout(function(){ paint(); hide(); }, 300);
  }
});

/* wall: Escape does nothing, keep focus inside the prompt */
document.addEventListener("keydown", function(e){
  if (!pop || pop.hidden) return;
  if (e.key === "Escape") { e.preventDefault(); return; }
  if (e.key === "Tab") {
    var f = Array.prototype.filter.call(pop.querySelectorAll("a[href], button"), function(x){ return x.offsetParent !== null; });
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length-1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length-1]) { e.preventDefault(); f[0].focus(); }
  }
});
window.addEventListener("storage", function(e){ if (e.key === KEY) { paint(); if (followed()) hide(); } });
})();

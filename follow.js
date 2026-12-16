/* follow prompt, two-step like the reference: Follow on X, then confirm with "I've followed" */
(function(){
"use strict";
var AT = "fl-follow-at", HANDLE = "heybhumi_", MIN_WAIT = 3000, MAX_AGE = 24 * 3600 * 1000;
var root = document.documentElement;
/* no saved unlock: the popup shows again on every fresh page load.
   The Follow tap is remembered in localStorage (plus sessionStorage), so it survives a reload
   or a new webview when the user comes back from the X app. */
var unlockedNow = false;
var notYetShown = false;
function readAt(store){ try { return +window[store].getItem(AT) || 0; } catch(e){ return 0; } }
function clickedAt(){
  var at = Math.max(readAt("localStorage"), readAt("sessionStorage"));
  if (!at) return 0;
  var age = Date.now() - at;
  if (age < -60000 || age > MAX_AGE) return 0; /* ignore stale or broken values */
  return at;
}
function saveAt(){
  var v = String(Date.now());
  try { localStorage.setItem(AT, v); } catch(e){}
  try { sessionStorage.setItem(AT, v); } catch(e){}
}
function clearAt(){
  try { localStorage.removeItem(AT); } catch(e){}
  try { sessionStorage.removeItem(AT); } catch(e){}
}

var pop = document.getElementById("fpop");
var lastFocus = null;
function q(s){ return pop.querySelector(s); }
function show(){
  if (!pop || unlockedNow) { root.classList.remove("fl-wall"); return; }
  if (/bot\b|bot\/|crawler|spider|facebookexternalhit|embedly|quora link preview|outbrain|pinterest\/0\.|vkShare|W3C_Validator|inspectiontool/i.test(navigator.userAgent)) { root.classList.remove("fl-wall"); return; }
  lastFocus = document.activeElement;
  pop.hidden = false;
  root.classList.add("fl-wall");
  if (clickedAt()) q("[data-fpop-wait]").hidden = false;
  setTimeout(function(){ var b = q("[data-pop-follow]"); if (b) b.focus({preventScroll:true}); }, 60);
}
function hide(){
  if (!pop) return;
  pop.hidden = true;
  root.classList.remove("fl-wall");
  if (lastFocus && document.contains(lastFocus) && lastFocus.focus) lastFocus.focus({preventScroll:true});
}
function toast(msg){
  var t = document.getElementById("flToast"); if (!t) return;
  t.textContent = msg; t.classList.add("on");
  setTimeout(function(){ t.classList.remove("on"); }, 2600);
}
function unlock(){
  unlockedNow = true;
  notYetShown = false;
  clearAt();
  hide();
  toast("Unlocked, thanks for the follow!");
}
show();

/* Follow link: keep the current page in place where possible.
   The link has target=_blank. If an in-app browser ignores that and would replace this page,
   try window.open first; only if that is blocked, let the link navigate normally. */
document.addEventListener("click", function(e){
  var t = e.target.closest("a, button"); if (!t || !pop) return;
  if (t.hasAttribute("data-pop-follow")) {
    /* text stays the same, only the hint appears */
    saveAt();
    q("[data-fpop-wait]").hidden = false;
    q("[data-fpop-err]").hidden = true;
    if (t.target !== "_blank" || /Twitter|FBAN|FBAV|Instagram|Line\/|MicroMessenger/i.test(navigator.userAgent)) {
      var w = null;
      try { w = window.open(t.href, "_blank", "noopener"); } catch(err){ w = null; }
      if (w) e.preventDefault();
    }
    return;
  }
  if (t.hasAttribute("data-followed-check")) {
    var at = clickedAt(), err = q("[data-fpop-err]");
    var waited = at && Date.now() - at >= MIN_WAIT;
    /* safety valve: a second tap on "I've followed" after "Not yet" always lets the user in */
    if (waited || notYetShown) {
      err.hidden = true;
      unlock();
      return;
    }
    err.textContent = at ? "Not yet, follow @" + HANDLE + " on X first, then come back and tap \"I've followed\"." : "Not yet, tap \"Follow @" + HANDLE + " on X\" first.";
    err.hidden = false;
    notYetShown = true;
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
/* back/forward cache restore counts as opening the site again */
window.addEventListener("pageshow", function(e){
  if (!e.persisted || !pop) return;
  unlockedNow = false;
  notYetShown = false;
  q("[data-fpop-wait]").hidden = !clickedAt(); q("[data-fpop-err]").hidden = true;
  show();
});
/* returning from the X app without a reload: keep the hint if Follow was tapped */
document.addEventListener("visibilitychange", function(){
  if (document.visibilityState !== "visible" || !pop || pop.hidden) return;
  if (clickedAt()) q("[data-fpop-wait]").hidden = false;
});
})();

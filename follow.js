/* follow prompt, two-step like the reference: Follow on X, then confirm with "I've followed" */
(function(){
"use strict";
var AT = "fl-follow-at", HANDLE = "heybhumi_", MIN_WAIT = 3000;
var root = document.documentElement;
/* no saved unlock: the popup shows again on every fresh page load */
var unlockedNow = false;
function clickedAt(){ try { return +sessionStorage.getItem(AT) || 0; } catch(e){ return 0; } }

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
  try { sessionStorage.removeItem(AT); } catch(e){}
  hide();
  toast("Unlocked, thanks for the follow!");
}
show();

document.addEventListener("click", function(e){
  var t = e.target.closest("a, button"); if (!t || !pop) return;
  if (t.hasAttribute("data-pop-follow")) {
    /* opens X in a new tab; text stays the same, only the hint appears */
    try { sessionStorage.setItem(AT, String(Date.now())); } catch(err){}
    q("[data-fpop-wait]").hidden = false;
    q("[data-fpop-err]").hidden = true;
    return;
  }
  if (t.hasAttribute("data-followed-check")) {
    var at = clickedAt(), err = q("[data-fpop-err]");
    if (!at || Date.now() - at < MIN_WAIT) {
      err.textContent = at ? "Not yet, follow @" + HANDLE + " on X first, then come back and tap \"I've followed\"." : "Not yet, tap \"Follow @" + HANDLE + " on X\" first.";
      err.hidden = false; return;
    }
    err.hidden = true;
    unlock();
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
  q("[data-fpop-wait]").hidden = true; q("[data-fpop-err]").hidden = true;
  show();
});
})();

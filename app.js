(function(){
"use strict";
var FL = JSON.parse(document.getElementById("fl-data").textContent);
var ITEMS = FL.items, KINDS = FL.kinds, BY = {}, KL = {};
ITEMS.forEach(function(m){ BY[m.id] = m; });
KINDS.forEach(function(k){ KL[k[0]] = k; });
var HANDLE = "heybhumi_";
var FOLLOW = "https://x.com/intent/follow?screen_name=" + HANDLE;
var AV = "https://unavatar.io/x/" + HANDLE;
var $ = function(s, r){ return (r || document).querySelector(s); };
var $$ = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
function esc(s){ return String(s == null ? "" : s).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }
var state = { kind: "all", q: "", gpu: 0, sort: "mine" };

/* theme */
var root = document.documentElement;
function setTheme(t){ root.setAttribute("data-theme", t); try{ localStorage.setItem("fl-theme", t); }catch(e){} var mc = $('meta[name="theme-color"]'); if (mc) mc.content = t === "dark" ? "#1B1830" : "#FFF6E6"; }
$("#themeBtn").addEventListener("click", function(){ setTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark"); });

/* follow links everywhere */
$$("[data-follow]").forEach(function(a){ a.href = FOLLOW; a.target = "_blank"; a.rel = "noopener"; });
$$("[data-av]").forEach(function(i){ i.src = AV; i.alt = "@" + HANDLE; });

/* counts */
function count(k, cur){ return ITEMS.filter(function(m){ return (k === "all" || m.k === k) && !(cur && m.old); }).length; }
$$("[data-total]").forEach(function(e){ e.textContent = ITEMS.length; });

/* doors */
$("#doors").innerHTML = KINDS.map(function(k){
  return '<button class="door k-' + k[0] + '" type="button" data-kind="' + k[0] + '"><b>' + esc(k[1]) + '</b><small>' + esc(k[2]) + '</small><span class="n">' + count(k[0], 1) + (k[0] !== "hosted" ? ' <i class="fr">FREE</i>' : '') + '</span></button>';
}).join("");
$$("#doors .door").forEach(function(b){ b.addEventListener("click", function(){ setKind(b.dataset.kind); $("#browse").scrollIntoView({behavior:"smooth"}); }); });

/* chips */
$("#kinds").innerHTML = [["all","All"]].concat(KINDS.map(function(k){ return [k[0], k[1]]; })).map(function(k){
  return '<button class="chip" type="button" data-k="' + k[0] + '" aria-pressed="false">' + esc(k[1]) + '<em>' + count(k[0]) + '</em></button>';
}).join("");
$$("#kinds .chip").forEach(function(b){ b.addEventListener("click", function(){ setKind(b.dataset.k); }); });
var GPUS = [[0,"Any"],[4,"4 GB"],[8,"8 GB"],[12,"12 GB"],[16,"16 GB"],[24,"24 GB"],[48,"48 GB+"],[999,"Server"]];
$("#gpus").innerHTML = GPUS.map(function(g){ return '<button class="chip" type="button" data-g="' + g[0] + '" aria-pressed="' + (g[0] === 0) + '">' + g[1] + '</button>'; }).join("");
$$("#gpus .chip").forEach(function(b){ b.addEventListener("click", function(){ state.gpu = +b.dataset.g; $$("#gpus .chip").forEach(function(c){ c.setAttribute("aria-pressed", c === b); }); render(); }); });
$("#sort").addEventListener("change", function(e){ state.sort = e.target.value; render(); });
var q = $("#q"), qx = $("#qx");
q.addEventListener("input", function(){ state.q = q.value.trim().toLowerCase(); qx.hidden = !q.value; render(); });
qx.addEventListener("click", function(){ q.value = ""; state.q = ""; qx.hidden = true; render(); q.focus(); });
function setKind(k){ state.kind = k; $$("#kinds .chip").forEach(function(c){ c.setAttribute("aria-pressed", c.dataset.k === k); }); $("#gpuRow").hidden = !(k === "all" || k === "local"); render(); }

/* filtering */
function hay(m){ return [m.n, m.d, m.w, m.tag, m.sub, m.repo, m.prov, (m.hosts || []).map(function(h){ return h.h + " " + h.id; }).join(" ")].join(" ").toLowerCase(); }
function visible(){
  return ITEMS.filter(function(m){
    if (state.kind !== "all" && m.k !== state.kind) return false;
    if (state.gpu && m.k === "local" && m.vr > state.gpu) return false;
    if (state.q && hay(m).indexOf(state.q) < 0) return false;
    return true;
  });
}
function sorted(list){
  var l = list.slice();
  if (state.sort === "az") l.sort(function(a, b){ return a.n.localeCompare(b.n); });
  if (state.sort === "cheap") l.sort(function(a, b){ return (a.pin == null ? (a.k === "hosted" ? 99 : -1) : a.pin) - (b.pin == null ? (b.k === "hosted" ? 99 : -1) : b.pin); });
  return l;
}
function order(){ var o = []; var v = sorted(visible()); KINDS.forEach(function(k){ v.forEach(function(m){ if (m.k === k[0]) o.push(m); }); }); return o.length ? o : ITEMS; }

function card(m){
  var foot = m.k === "hosted" ? '<span><b>' + esc(m.prov) + '</b> · cheapest</span>' : '<span>' + esc(m.sub) + '</span>';
  return '<button class="card" type="button" data-id="' + m.id + '" aria-label="' + esc(m.n) + ', open details">' +
    '<span class="band k-' + m.k + '">' + (m.free ? '<span class="bfree">FREE</span>' : esc(KL[m.k][1])) + (m.new ? ' <span class="bnew">NEW</span>' : '') + (m.adult ? ' <span class="badge18">18+</span>' : '') + '<span class="tag">' + esc(m.tag) + '</span></span>' +
    '<span class="body"><h4>' + esc(m.n) + '</h4><p>' + esc(m.d) + '</p><span class="foot">' + foot + '<span class="go" aria-hidden="true">&rarr;</span></span></span></button>';
}
function render(){
  var v = sorted(visible()), out = "";
  KINDS.forEach(function(k){
    var g = v.filter(function(m){ return m.k === k[0]; });
    if (!g.length) return;
    out += '<section class="group" aria-label="' + esc(k[1]) + '"><div class="group-h"><span class="dot k-' + k[0] + '"></span><h3>' + esc(k[1]) + '</h3><span>' + esc(k[2]) + '</span></div>';
    var curr = g.filter(function(m){ return !m.old; }), olds = g.filter(function(m){ return m.old; });
    if (k[0] === "local" && state.sort === "mine"){
      var tiers = [];
      curr.slice().sort(function(a, b){ return a.vr - b.vr; }).forEach(function(m){ if (tiers.indexOf(m.tag) < 0) tiers.push(m.tag); });
      tiers.forEach(function(t){ out += '<div class="sub-h">' + esc(t === "Server" ? "Server, 220 GB+" : t + " GPU") + '</div><div class="grid">' + curr.filter(function(m){ return m.tag === t; }).map(card).join("") + '</div>'; });
    } else if (k[0] === "hosted" && state.sort === "mine"){
      var hs = curr.slice().sort(function(a, b){ return a.pin - b.pin; });
      var provs = [];
      hs.forEach(function(m){ if (provs.indexOf(m.prov) < 0) provs.push(m.prov); });
      provs.forEach(function(p){ out += '<div class="sub-h">Cheapest on ' + esc(p) + ', low to high</div><div class="grid">' + hs.filter(function(m){ return m.prov === p; }).map(card).join("") + '</div>'; });
    } else if (curr.length) {
      out += '<div class="grid">' + curr.map(card).join("") + '</div>';
    }
    if (olds.length) out += '<details class="older"' + (state.q || !curr.length ? ' open' : '') + '><summary>Older picks that still work (' + olds.length + ')</summary><div class="grid">' + olds.map(card).join("") + '</div></details>';
    out += '</section>';
  });
  $("#list").innerHTML = out || '<div class="empty">Nothing matches. Try a shorter search or a bigger GPU.</div>';
  $$("#list .card").forEach(function(c){ c.addEventListener("click", function(){ go(c.dataset.id); }); });
}

/* modal */
var cur = null, lastFocus = null, openedHere = false;
function pageURL(m){ return location.origin + "/" + m.id + "/"; }
function sheetHTML(m){
  var h = '<h2 id="shTitle">' + esc(m.n) + '</h2><p class="d">' + esc(m.d) + '</p>';
  var share = "https://x.com/intent/post?text=" + encodeURIComponent(m.n + ", free uncensored AI picks by @" + HANDLE) + "&url=" + encodeURIComponent(pageURL(m));
  h += '<div class="acts"><a class="btn ink" href="' + esc(m.u) + '" target="_blank" rel="noopener">' + esc(m.ul) + ' &nearr;</a>' +
       '<button class="btn sm" type="button" data-copy="' + esc(pageURL(m)) + '">Copy link</button>' +
       '<a class="btn sm" href="' + share + '" target="_blank" rel="noopener">Share on X</a></div>';
  h += '<div class="facts">' + m.f.map(function(f){ return '<div class="fact"><span>' + esc(f[0]) + '</span><b>' + esc(f[1]) + '</b></div>'; }).join("") + '</div>';
  h += '<div class="blk"><h3>What it is</h3><p>' + esc(m.w) + '</p></div>';
  if (m.hosts){
    h += '<div class="blk"><h3>Where to run it</h3><div class="hosts">' + m.hosts.map(function(x){
      return '<div class="host"><div class="hh"><span>' + esc(x.h) + '</span><span>' + esc(x.i) + ' / ' + esc(x.o) + '</span></div><div class="hp">' + esc(x.a) + ' · per 1M in / out · ' + esc(x.c) + ' context</div><div class="hp"><code>' + esc(x.id) + '</code></div><a href="' + esc(x.src) + '" target="_blank" rel="noopener">Host page &nearr;</a></div>';
    }).join("") + '</div></div>';
    if (m.cheapest) h += '<div class="blk"><h3>Cheapest way</h3><p>' + esc(m.cheapest) + '</p></div>';
  }
  if (m.steps) h += '<div class="blk"><h3>' + esc(m.steps[0]) + '</h3><ol>' + m.steps[1].map(function(s){ return '<li>' + esc(s) + '</li>'; }).join("") + '</ol></div>';
  if (m.code) h += '<div class="blk"><p class="code-t">' + esc(m.code[0]) + '</p><div class="code"><button class="copy" type="button" data-copy="' + esc(m.code[2]) + '">Copy</button><pre><code>' + esc(m.code[2]) + '</code></pre></div>' + (m.note ? '<p>' + esc(m.note) + '</p>' : '') + '</div>';
  if (m.links) h += '<div class="blk links">' + m.links.map(function(l){ return '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + ' &nearr;</a>'; }).join("") + '</div>';
  h += '<div class="fol"><div class="me"><img src="' + AV + '" alt="" width="46" height="46" loading="lazy"><div><b>Picked by @' + HANDLE + '</b><small>New free uncensored picks land on X first.</small></div></div><a class="btn sm" href="' + FOLLOW + '" target="_blank" rel="noopener">Follow @' + HANDLE + ' on X</a></div>';
  var o = order(), i = Math.max(0, o.indexOf(m));
  h += '<div class="sh-nav"><button class="btn sm" type="button" id="shPrev">&larr; Prev</button><span>' + (i + 1) + ' / ' + o.length + '</span><button class="btn sm" type="button" id="shNext">Next &rarr;</button></div>';
  return h;
}
function openM(id){
  var m = BY[id]; if (!m) return false;
  if (!cur) lastFocus = document.activeElement;
  cur = m;
  var sh = $("#sheet");
  $("#shKind").textContent = (m.free ? "FREE · " : "") + KL[m.k][1] + (m.new ? " · NEW" : "") + (m.old ? " · older pick" : "") + (m.adult ? " · 18+" : "");
  $("#shHead").className = "sh-head k-" + m.k;
  $("#shBody").innerHTML = sheetHTML(m);
  $("#shBody").scrollTop = 0;
  sh.classList.add("on"); sh.setAttribute("aria-hidden", "false");
  $("#scrim").classList.add("on"); document.body.classList.add("lock");
  $("#shPrev").addEventListener("click", function(){ step(-1); });
  $("#shNext").addEventListener("click", function(){ step(1); });
  document.title = m.n + ": free & uncensored | Free Uncensored Models";
  setTimeout(function(){ $("#shClose").focus({preventScroll:true}); }, 50);
  return true;
}
function hideM(){
  if (!cur) return;
  cur = null;
  $("#sheet").classList.remove("on"); $("#sheet").setAttribute("aria-hidden", "true");
  $("#scrim").classList.remove("on"); document.body.classList.remove("lock");
  document.title = FL.title;
  if (lastFocus && document.contains(lastFocus)) lastFocus.focus({preventScroll:true});
}
function go(id){ openedHere = true; location.hash = "m/" + id; }
function closeM(){
  if (!cur) return;
  if (openedHere){ openedHere = false; history.back(); }
  else { history.replaceState(null, "", location.pathname + location.search); hideM(); }
}
function step(d){ if (!cur) return; var o = order(), i = o.indexOf(cur); if (i < 0) i = 0; var n = o[(i + d + o.length) % o.length]; history.replaceState(null, "", "#m/" + n.id); openM(n.id); }
function route(){
  var mm = location.hash.match(/^#m\/([\w.-]+)$/);
  if (mm && BY[mm[1]]) openM(mm[1]); else hideM();
}
window.addEventListener("hashchange", route);
$("#shClose").addEventListener("click", closeM);
$("#scrim").addEventListener("click", closeM);
document.addEventListener("keydown", function(e){
  if (e.key === "Escape") closeM();
  if (cur && e.key === "ArrowRight") step(1);
  if (cur && e.key === "ArrowLeft") step(-1);
  if (!cur && e.key === "/" && document.activeElement !== q){ e.preventDefault(); q.focus(); }
});

/* copy */
var snackT;
function snack(t){ var s = $("#snack"); s.textContent = t; s.classList.add("on"); clearTimeout(snackT); snackT = setTimeout(function(){ s.classList.remove("on"); }, 1600); }
document.addEventListener("click", function(e){
  var b = e.target.closest("[data-copy]"); if (!b) return;
  var t = b.getAttribute("data-copy");
  (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function(){ snack("Copied"); }, function(){ snack("Long press to copy"); });
});

/* follow nudge, closable, once per visit */
function nudge(){
  try{ if (sessionStorage.getItem("fl-nudge") || localStorage.getItem("fl-followed")) return; }catch(e){}
  var t = $("#toast"); t.classList.add("on");
  $("#toastX").addEventListener("click", function(){ t.classList.remove("on"); try{ sessionStorage.setItem("fl-nudge", "1"); }catch(e){} });
  $("#toastGo").addEventListener("click", function(){ t.classList.remove("on"); try{ localStorage.setItem("fl-followed", "1"); }catch(e){} });
}
setTimeout(nudge, 6000);

setKind("all");
route();
})();

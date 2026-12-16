#!/usr/bin/env python3
"""filterless / Free Uncensored Models site generator.
Rebuild:  SITE_BASE=https://example.vercel.app python3 build.py [outdir]
Every absolute URL comes from BASE below."""
import os, sys, json, html, shutil, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import E, KINDS, CHECKED

BASE = os.environ.get("SITE_BASE", "https://unsensored-model.github.io").rstrip("/")
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = _args[0] if _args else "/workspace/unsensored-site"
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
HANDLE = "heybhumi_"
FOLLOW = "https://x.com/intent/follow?screen_name=" + HANDLE
SITE = "Free Uncensored Models"
BRAND = "filterless"
TITLE = SITE + " · free AI chats, APIs, local & image models | " + BRAND
KL = {k[0]: k for k in KINDS}
e = lambda s: html.escape(str(s), quote=True)

# patch two lines for precision
for m in E:
    if m["id"] == "kobold-lite":
        m["steps"][1][2] = "Pick a model from the AI Horde list and a mode such as chat or story."
    if m["id"] == "perchance-character-chat":
        m["w"] = "A Perchance page for making characters with their own persona, then chatting with them. Perchance titles it online, free, no sign-up and unlimited."

NOT_UNC = {"stheno-v3-2", "cydonia-24b"}
def og_title(m):
    k = m["k"]
    if k == "hosted": return m["n"] + ": uncensored, cheapest way + setup"
    if k == "local" and m["id"] in NOT_UNC: return m["n"] + ": free local roleplay model, setup + links"
    if m["id"].startswith("perchance"): return m["n"] + ": free, no sign-up, setup + links"
    if m["id"] == "venice-free-plan": return "Venice free plan: free AI chat, 10 prompts a day + setup"
    if m["id"] == "cyberrealistic-pony": return m["n"] + ": free open checkpoint, setup + links"
    if m["id"] in ("kobold-lite", "artbot", "ai-horde-text-api", "ai-horde-image-api"): return m["n"] + ": free uncensored models, setup + links"
    return m["n"] + ": free & uncensored, setup + links"
def og_desc(m):
    return m["d"] + " Direct link and setup, picked by @" + HANDLE + "."

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="2" y="2" width="36" height="36" rx="10" fill="#FF6B4A" stroke="#16130F" stroke-width="3"/><path d="M10 12h20l-7.5 9.5v7l-5 2.5v-9.5z" fill="#FFF6E6" stroke="#16130F" stroke-width="2.5" stroke-linejoin="round"/><path d="M8.5 31.5 31.5 8.5" stroke="#16130F" stroke-width="3.2" stroke-linecap="round"/></svg>'
XG = '<svg class="xg" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8L17.8 3Zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5Z"/></svg>'
SUN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a6.6 6.6 0 0 0 9.8 9.8Z"/></svg>'
FAV = "data:image/svg+xml," + LOGO.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"').replace("#", "%23").replace('"', "'")

def head(title, desc, url, img, alt):
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@{HANDLE}">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{e(alt)}">
<meta name="theme-color" content="#FFF6E6">
<link rel="icon" href="{FAV}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=DM+Mono:wght@500&family=DM+Sans:opsz,wght@9..40,400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script>try{{var t=localStorage.getItem("fl-theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script><script>(function(){{var f=false;try{{f=localStorage.getItem("fl-unlocked-v2")==="1"}}catch(e){{}}var d=document.documentElement;if(f)d.classList.add("fl-followed");else if(!/bot|crawl|spider|preview|facebookexternalhit|twitter|slack|discord|telegram|whatsapp/i.test(navigator.userAgent))d.classList.add("fl-wall")}})();</script>
'''

def header():
    return f'''<header class="top"><div class="wrap">
  <a class="logo" href="/" aria-label="{SITE} home">{LOGO}<span>{BRAND}<small>free uncensored models</small></span></a>
  <nav class="nav" aria-label="Sections"><a href="/#browse">Browse</a><a href="/#words">Words</a></nav>
  <button class="icon-btn" id="themeBtn" type="button" aria-label="Switch light or dark theme">{SUN}</button>
  <a class="btn coral sm follow-top" href="{FOLLOW}" data-follow target="_blank" rel="noopener">{XG}<span class="t-long">Follow&nbsp;</span>@{HANDLE}</a>
</div></header>'''

def follow_popup():
    return f'''<div class="fpop" id="fpop" role="dialog" aria-modal="true" aria-labelledby="fpopTitle" hidden>
  <div class="fpop-card">
    <div class="fpop-av"><img src="https://unavatar.io/x/{HANDLE}" alt="@{HANDLE}" width="84" height="84"><span class="fpop-x" aria-hidden="true">{XG}</span></div>
    <span class="fpop-who">@{HANDLE}</span>
    <span class="fpop-tag"><i></i>free uncensored models &middot; updated {CHECKED}</span>
    <h2 id="fpopTitle">Get the next free model first</h2>
    <p>This list stays free. Follow <b>@{HANDLE}</b> on X and new free uncensored picks reach you before they disappear.</p>
    <a class="btn coral fpop-go" href="{FOLLOW}" data-follow data-pop-follow target="_blank" rel="noopener">{XG} Follow @{HANDLE} on X</a>
    <button class="btn fpop-done" type="button" data-followed-check>I've followed</button>
    <p class="fpop-err" data-fpop-err role="alert" hidden></p>
    <p class="fpop-ok" data-fpop-ok role="status" hidden>Thanks for the follow, opening the list&hellip;</p>
    <p class="fpop-wait" data-fpop-wait hidden>Followed? Tap "I've followed" to unlock.</p>
    <p class="fpop-fine">Follow once and this stays open on this device.</p>
  </div>
</div>
<div class="fl-toast" id="flToast" role="status" aria-live="polite"></div>
'''

def footer():
    return f'''<div class="wrap"><div class="foot-cta">
  <div class="me"><img data-av src="https://unavatar.io/x/{HANDLE}" alt="@{HANDLE}" width="56" height="56" loading="lazy"><div><h3>Want the next drop?</h3><p>New free uncensored models and AI tools land on X first.</p></div></div>
  <a class="btn" href="{FOLLOW}" data-follow target="_blank" rel="noopener">{XG} Follow @{HANDLE} on X</a>
</div></div>
<footer class="bottom"><div class="wrap"><p><b>{SITE}</b> by {BRAND}, picked by <a href="https://x.com/{HANDLE}" target="_blank" rel="noopener">@{HANDLE}</a>. Links checked {CHECKED}. Prices and limits are what each host shows; they change, so check the host page before you pay. Read each model license and follow the law where you live.</p></div></footer>'''

def detail_html(m):
    """server rendered detail, same blocks as the modal"""
    h = ('<p class="oldnote">Older pick that still works. <a href="/">See the newest free picks</a>.</p>' if m.get("old") else "") + f'<h2>{e(m["n"])}</h2><p class="d">{e(m["d"])}</p>'
    h += f'<div class="acts"><a class="btn ink" href="{e(m["u"])}" target="_blank" rel="noopener">{e(m["ul"])} &nearr;</a><a class="btn sm" href="/#m/{m["id"]}">See it in the full list</a></div>'
    h += '<div class="facts">' + "".join(f'<div class="fact"><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in m["f"]) + '</div>'
    h += f'<div class="blk"><h3>What it is</h3><p>{e(m["w"])}</p></div>'
    if m.get("hosts"):
        h += '<div class="blk"><h3>Where to run it</h3><div class="hosts">' + "".join(
            f'<div class="host"><div class="hh"><span>{e(x["h"])}</span><span>{e(x["i"])} / {e(x["o"])}</span></div><div class="hp">{e(x["a"])} · per 1M in / out · {e(x["c"])} context</div><div class="hp"><code>{e(x["id"])}</code></div><a href="{e(x["src"])}" target="_blank" rel="noopener">Host page &nearr;</a></div>'
            for x in m["hosts"]) + '</div></div>'
        if m.get("cheapest"): h += f'<div class="blk"><h3>Cheapest way</h3><p>{e(m["cheapest"])}</p></div>'
    if m.get("steps"):
        h += f'<div class="blk"><h3>{e(m["steps"][0])}</h3><ol>' + "".join(f"<li>{e(s)}</li>" for s in m["steps"][1]) + '</ol></div>'
    if m.get("code"):
        h += f'<div class="blk"><p class="code-t">{e(m["code"][0])}</p><div class="code"><pre><code>{e(m["code"][2])}</code></pre></div>' + (f'<p>{e(m["note"])}</p>' if m.get("note") else "") + '</div>'
    if m.get("links"):
        h += '<div class="blk links">' + "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)} &nearr;</a>' for t, u in m["links"]) + '</div>'
    h += f'<div class="fol"><div class="me"><img src="https://unavatar.io/x/{HANDLE}" alt="" width="46" height="46" loading="lazy"><div><b>Picked by @{HANDLE}</b><small>New free uncensored picks land on X first.</small></div></div><a class="btn sm" href="{FOLLOW}" data-follow target="_blank" rel="noopener">Follow @{HANDLE} on X</a></div>'
    return h

WORDS = [
 ("Uncensored", "A model tuned so it does not refuse or lecture. How far it goes depends on the model and your system prompt."),
 ("Abliterated", "Refusal behaviour removed straight from the weights, with no retraining. Usually keeps most of the original smarts."),
 ("Heretic", "A newer automatic way to strip refusals from a model. Names with heretic were made with that tool."),
 ("VRAM", "Your graphics card memory. Bigger models need more. A 4 bit GGUF quant lets a model fit in less."),
 ("GGUF", "The file format LM Studio, Ollama and llama.cpp load. Look for a GGUF repo when the official one only has safetensors."),
 ("Checkpoint", "A full image model file. Drop it into ComfyUI or Forge and pick it in the loader."),
]

def index():
    data = {"title": TITLE, "kinds": KINDS, "items": E}
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    desc = "The newest free uncensored AI models, Dec 2026: no sign-up chats, free API tiers, free downloads matched to your GPU, uncensored image models and cheap paid APIs. Direct links and setup, picked by @" + HANDLE + "."
    n = len(E)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
{head(TITLE, desc, BASE + "/", BASE + "/og/home.png", "Free Uncensored Models, picked by @" + HANDLE)}
</head>
<body>
<a class="skip" href="#browse">Skip to the models</a>
{header()}
<main>
<section class="hero"><div class="wrap">
  <div>
    <span class="sticker"><i></i>{sum(1 for m in E if m.get("free"))} free picks · updated {CHECKED}</span>
    <h1>Free <span class="mark">Uncensored</span> Models</h1>
    <p class="lede">The newest uncensored AI as of December 2026, <b>free first</b>. Chats you open <b>without signing up</b>, <b>free API tiers</b> and no-key options, <b>free downloads</b> matched to your GPU, uncensored image models, and cheap paid APIs last. Every link goes to the source, with setup you can copy. Picked by <a href="https://x.com/{HANDLE}" target="_blank" rel="noopener">@{HANDLE}</a>.</p>
    <div class="cta"><a class="btn ink" href="#browse">Browse all <span data-total>{n}</span> &darr;</a><a class="btn coral" href="{FOLLOW}" data-follow target="_blank" rel="noopener">{XG} Follow @{HANDLE}</a></div>
  </div>
  <div class="stack" aria-hidden="true">
    <div class="s s1">Free chats<span>open a tab, start typing</span></div>
    <div class="s s2">Free API tiers<span>newest DeepSeek, $0</span></div>
    <div class="s s3">Free downloads<span>4 GB laptop to server</span></div>
  </div>
</div></section>
<div class="wrap"><span class="eyebrow">Pick your lane</span><div class="doors" id="doors"></div></div>
<section class="sec" id="browse"><div class="wrap">
  <span class="eyebrow">The list</span><h2>Every pick</h2>
  <p class="sec-p">Tap any card for prices, limits, model IDs and copy-paste setup. Set your GPU and models that won't fit get hidden.</p>
  <div class="tools">
    <div class="search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <label class="vh" for="q">Search</label><input id="q" type="search" placeholder="Search models, hosts, tags" autocomplete="off" spellcheck="false"><button id="qx" type="button" aria-label="Clear search" hidden>&times;</button></div>
    <div class="chips" id="kinds" role="group" aria-label="Filter by type"></div>
    <div class="row2"><div class="row2" id="gpuRow"><span class="lbl">My GPU</span><div class="gpu" id="gpus" role="group" aria-label="GPU memory, local models"></div></div>
      <label class="vh" for="sort">Sort</label><select class="sort" id="sort"><option value="mine">Grouped</option><option value="cheap">Cheapest first</option><option value="az">A to Z</option></select></div>
  </div>
  <div id="list"><noscript><p>Turn on JavaScript for filters. Every model also has its own page:</p>{"".join(f'<p><a href="/{m["id"]}/">{e(m["n"])}</a></p>' for m in E)}</noscript></div>
</div></section>
<section class="sec" id="words"><div class="wrap"><span class="eyebrow">Quick words</span><h2>What the tags mean</h2>
  <div class="words">{"".join(f'<div class="word"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in WORDS)}</div></div></section>
</main>
{footer()}
<div class="scrim" id="scrim"></div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="shTitle" aria-hidden="true">
  <div class="sh-head" id="shHead"><span id="shKind"></span><button class="icon-btn" id="shClose" type="button" aria-label="Close">&times;</button></div>
  <div class="sh-body" id="shBody"></div>
</div>
{follow_popup()}
<div class="snack" id="snack" role="status"></div>
<script id="fl-data" type="application/json">{js}</script>
<script src="/follow.js" defer></script>
<script src="/app.js" defer></script>
</body>
</html>
'''

def model_page(m):
    url = f"{BASE}/{m['id']}/"
    t = og_title(m) + " | " + SITE
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
{head(t, og_desc(m), url, f"{BASE}/og/{m['id']}.png", m["n"] + ", " + KL[m["k"]][1] + ", picked by @" + HANDLE)}
<script>if(!/bot|crawl|spider|preview|facebookexternalhit|twitter|slack|discord|telegram|whatsapp/i.test(navigator.userAgent)&&location.search.indexOf("stay")<0)location.replace("/#m/{m['id']}");</script>
</head>
<body>
{header()}
<main class="wrap mpage">
  <a class="back" href="/">&larr; All {len(E)} free uncensored picks</a>
  <article class="panel"><div class="sh-head k-{m['k']}"><span>{e(KL[m['k']][1])}{" · 18+" if m.get("adult") else ""}</span></div><div class="sh-body">{detail_html(m)}</div></article>
</main>
{footer()}
{follow_popup()}
<script src="/follow.js" defer></script>
<script>document.getElementById("themeBtn").onclick=function(){{var r=document.documentElement,t=r.getAttribute("data-theme")==="dark"?"light":"dark";r.setAttribute("data-theme",t);try{{localStorage.setItem("fl-theme",t)}}catch(e){{}}}};</script>
</body>
</html>
'''

def main():
    os.makedirs(OUT, exist_ok=True)
    # clear old generated model dirs that are no longer listed? keep all current ids
    for f in ("styles.css", "app.js", "follow.js"):
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
    open(os.path.join(OUT, "index.html"), "w").write(index())
    for m in E:
        d = os.path.join(OUT, m["id"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(model_page(m))
    open(os.path.join(OUT, "404.html"), "w").write(f'''<!DOCTYPE html><html lang="en" data-theme="light"><head>{head("Not found | " + SITE, "This page does not exist. See every free uncensored model.", BASE + "/", BASE + "/og/home.png", SITE)}</head><body>{header()}<main class="wrap mpage"><h2>Nothing here</h2><p><a class="btn ink" href="/">See all {len(E)} free uncensored picks</a></p></main>{footer()}{follow_popup()}<script src="/follow.js" defer></script></body></html>''')
    urls = [BASE + "/"] + [f"{BASE}/{m['id']}/" for m in E]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(OUT, "favicon.svg"), "w").write(LOGO.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    if "--no-og" not in sys.argv:
        import og
        og.make_all(E, KINDS, os.path.join(OUT, "og"))
    print("built", len(E), "entries into", OUT, "base", BASE)

if __name__ == "__main__":
    main()

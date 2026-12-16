import re, subprocess, html
LOCAL = ["dolphin-3-8b","neuraldaredevil-8b","stheno-v3-2","gemma-3-12b","deepseek-r1-14b","dolphin-mistral-24b","cydonia-24b","qwq-32b","llama-3-3-70b"]
def page(slug):
    return subprocess.run(["git","-C","/workspace/unsensored-site","show","c6ddf0e:%s/index.html"%slug],capture_output=True,text=True).stdout
import os, json as _j
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "local_frozen.json")
def parse(slug):
    if os.path.exists(_F):
        for p in _j.load(open(_F)):
            if p["slug"] == slug: return p
    t = page(slug)
    g = lambda p: (re.search(p,t,re.S).group(1).strip() if re.search(p,t,re.S) else None)
    tier = g(r'class="pill solid"[^>]*>(.*?)<')
    name = html.unescape(g(r'<h1>(.*?)</h1>'))
    desc = html.unescape(g(r'<p class="desc">(.*?)</p>'))
    repo = g(r'<p class="repo">(.*?)</p>')
    ollama = html.unescape(g(r'<pre><code>(.*?)</code></pre>') or '')
    lic = g(r'The card lists it as (.*?)\.</p>')
    onote = html.unescape(re.sub(r'<[^>]+>','',g(r'<h2>Ollama</h2>\s*<p>(.*?)</p>') or ''))
    vr = {"8 GB":8,"12 GB":12,"16 GB":16,"24 GB":24}.get(tier, 48)
    return dict(slug=slug,tier=tier,name=name,desc=desc,repo=repo,ollama=ollama,license=lic,onote=onote,vr=vr)
if __name__=="__main__":
    for s in LOCAL: print(parse(s))

import os
from PIL import Image, ImageDraw, ImageFont
G = "/usr/share/fonts/truetype/sand-box/google/"
BR = G + "Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf"
MONO = G + "DM Mono/DMMono-Medium.ttf"
COL = {"web":"#FF9FC6","api":"#8DD4FF","local":"#FFD650","hosted":"#C4B2FF","image":"#FFA77A"}
INK = "#16130F"; BG = "#FFF6E6"; CORAL = "#FF6B4A"
W, H = 1200, 630
NOUNC = {"perchance-ai-chat","perchance-character-chat","venice-free-plan","cyberrealistic-pony","stheno-v3-2","cydonia-24b"}

def font(size, wght=800):
    f = ImageFont.truetype(BR, size)
    try:
        vals = []
        for a in f.get_variation_axes():
            n = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]
            n = n.lower()
            vals.append(wght if n == "weight" else (min(max(size, a["minimum"]), a["maximum"]) if "optical" in n else a["default"]))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f
def mono(size): return ImageFont.truetype(MONO, size)

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(11, H, 22):
        for x in range(11, W, 22):
            d.ellipse((x-1.3, y-1.3, x+1.3, y+1.3), fill="#EADCC3")
    return im, d

def logo(d, x, y, s=54):
    k = s / 40
    d.rounded_rectangle((x+2*k, y+2*k, x+38*k, y+38*k), radius=10*k, fill=CORAL, outline=INK, width=max(3, int(3*k)))
    pts = [(10,12),(30,12),(22.5,21.5),(22.5,28.5),(17.5,31),(17.5,21.5)]
    d.polygon([(x+a*k, y+b*k) for a, b in pts], fill=BG, outline=INK, width=max(2, int(2.5*k)))
    d.line((x+8.5*k, y+31.5*k, x+31.5*k, y+8.5*k), fill=INK, width=max(3, int(3.2*k)))

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def pill(d, x, y, text, f, fill, fg, pad=16, h=46):
    w = d.textlength(text, font=f) + pad*2
    d.rounded_rectangle((x, y, x+w, y+h), radius=h//2, fill=fill, outline=INK, width=3)
    d.text((x+pad, y+h/2), text, font=f, fill=fg, anchor="lm")
    return x + w

def footer(d):
    logo(d, 60, 548, 50)
    d.text((122, 573), "filterless", font=font(34, 800), fill=INK, anchor="lm")
    f = mono(24); t = "picked by @heybhumi_"
    d.text((W-60, 573), t, font=f, fill=INK, anchor="rm")

def model(m, kinds, path):
    im, d = base()
    c = COL[m["k"]]
    x0, y0, x1, y1 = 52, 46, 1148, 520
    d.rounded_rectangle((x0+14, y0+14, x1+14, y1+14), radius=34, fill=INK)
    d.rounded_rectangle((x0, y0, x1, y1), radius=34, fill=c, outline=INK, width=5)
    kl = dict((k[0], k[1]) for k in kinds)[m["k"]].upper()
    nx = pill(d, 92, 86, kl, mono(22), INK, "#FFFFFF")
    nx = pill(d, nx+12, 86, ("FREE" + (" · NEW" if m.get("new") else "") + ("" if m["id"] in NOUNC else " · UNCENSORED")) if m.get("free") else "UNCENSORED · PAY PER TOKEN", mono(22), "#FFFFFF", INK)
    if m.get("adult"): pill(d, nx+12, 86, "18+", mono(22), CORAL, INK)
    size = 104
    while True:
        f = font(size, 800); lines = wrap(d, m["n"], f, 1000)
        if (len(lines) <= 2 and size*1.02*len(lines) <= 240) or size <= 54: break
        size -= 4
    y = 168
    for ln in lines[:3]:
        d.text((92, y), ln, font=f, fill=INK); y += int(size*1.04)
    sub = m["tag"] + "  ·  " + (("cheapest on " + m["prov"]) if m["k"] == "hosted" else m["sub"])
    d.text((92, 452), sub, font=font(36, 600), fill=INK, anchor="lm")
    d.text((1108, 452), "setup + links  \u2192", font=font(30, 700), fill=INK, anchor="rm")
    footer(d)
    im.save(path, optimize=True)

def home(items, kinds, path):
    im, d = base()
    sz = 150
    while ImageDraw.Draw(im).textlength("UNCENSORED", font=font(sz, 800)) > 700: sz -= 4
    F = font(sz, 800); lh = int(sz * 0.98); y0 = 95
    d.text((60, y0), "FREE", font=F, fill=INK)
    d.text((60, y0 + lh), "UNCENSORED", font=F, fill=INK)
    bb = d.textbbox((60, y0 + 2*lh), "MODELS", font=F)
    d.rectangle((54, bb[3] - int(sz*0.28), bb[2] + 8, bb[3] + 6), fill=COL["web"])
    d.text((60, y0 + 2*lh), "MODELS", font=F, fill=INK)
    cards = [("web","Free chats"),("api","Free APIs"),("local","Free downloads"),("image","Free image models"),("hosted","Paid APIs")]
    y = 70
    for i, (k, t) in enumerate(cards):
        x = 800 + (i % 2) * 18
        d.rounded_rectangle((x+7, y+7, x+340+7, y+74+7), radius=18, fill=INK)
        d.rounded_rectangle((x, y, x+340, y+74), radius=18, fill=COL[k], outline=INK, width=4)
        n = sum(1 for m in items if m["k"] == k and not m.get("old"))
        d.text((x+20, y+37), t, font=font(28, 700), fill=INK, anchor="lm")
        d.text((x+320, y+37), str(n), font=font(34, 800), fill=INK, anchor="rm")
        y += 90
    footer(d)
    im.save(path, optimize=True)

def make_all(items, kinds, outdir):
    os.makedirs(outdir, exist_ok=True)
    home(items, kinds, os.path.join(outdir, "home.png"))
    for m in items:
        model(m, kinds, os.path.join(outdir, m["id"] + ".png"))

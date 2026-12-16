import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import M as HOSTED
from local_parse import LOCAL, parse

CHECKED = "16 Dec 2026"
KINDS = [
  ("web",    "Free in browser", "No sign-up, just open a tab"),
  ("api",    "Free API",        "No account, no card"),
  ("local",  "On your PC",      "Runs offline on your GPU"),
  ("hosted", "Paid API",        "No GPU, pay per token"),
  ("image",  "Image models",    "Open checkpoints for ComfyUI"),
]
HORDE_NOTE = "AI Horde is free and community run. Volunteers share their GPUs and pick which models to serve, so what is online changes through the day."

E = []

# ---------- Free in browser ----------
E += [
 dict(id="kobold-lite", n="Kobold Lite", k="web", tag="no sign-up", sub="AI Horde",
  d="A browser chat and story writer that runs on AI Horde. It works with the anonymous key, so there is no account to make.",
  w="Kobold Lite is a chat, roleplay and story writing page. By default it sends your prompt to AI Horde, where volunteers serve open models. Its own settings say you can use the anonymous key 0000000000 or register for a free key. " + HORDE_NOTE,
  u="https://lite.koboldai.net/", ul="Open Kobold Lite",
  f=[["Price","$0"],["Sign-up","None, anonymous key 0000000000"],["Runs on","AI Horde volunteer GPUs"],["Models","Pick any model that is online"]],
  steps=("Start chatting", ["Open lite.koboldai.net.", "Keep the anonymous key 0000000000 or paste your own free AI Horde key.", "Pick a model from the AI Horde list, then pick chat, story or adventure mode.", "Type your first message. Replies can take a while when the queue is long."])),
 dict(id="perchance-ai-chat", n="Perchance AI Chat", k="web", tag="no sign-up", sub="Perchance",
  d="Open chat and roleplay in the browser. Perchance titles the page free, no sign-up and unlimited.",
  w="Perchance is a site of community made generators. Its AI Chat and Roleplay page opens straight into a chat with no account. You can steer the bot with your own instructions.",
  u="https://perchance.org/ai-chat", ul="Open Perchance AI Chat",
  f=[["Price","$0"],["Sign-up","None"],["Limit","Perchance says unlimited"],["Good for","Quick chat and roleplay"]],
  steps=("Start chatting", ["Open perchance.org/ai-chat.", "Write who the bot should be and how it should talk.", "Start the chat. Nothing to install and no login."])),
 dict(id="perchance-character-chat", n="Perchance AI Character Chat", k="web", tag="no sign-up", sub="Perchance",
  d="Build your own characters and chat with them for free. No account needed.",
  w="A Perchance page for making characters with their own persona and memory, then chatting with them. Perchance titles it online, free, no sign-up and unlimited.",
  u="https://perchance.org/ai-character-chat", ul="Open Character Chat",
  f=[["Price","$0"],["Sign-up","None"],["Limit","Perchance says unlimited"],["Good for","Custom characters"]],
  steps=("Make a character", ["Open perchance.org/ai-character-chat.", "Pick a starter character or create a new one.", "Write its persona and start the chat."])),
 dict(id="artbot", n="ArtBot", k="web", tag="no sign-up", sub="AI Horde images",
  d="Make images in the browser on AI Horde. ArtBot says it is free to use with no registration required.",
  w="ArtBot is a web app for image generation on AI Horde, the distributed open source network of volunteer GPUs. It has text to image, image to image, inpainting, ControlNet and a live paint mode. " + HORDE_NOTE,
  u="https://tinybots.net/artbot", ul="Open ArtBot",
  f=[["Price","$0"],["Sign-up","None"],["Runs on","AI Horde volunteer GPUs"],["Tools","Text to image, img2img, inpainting"]],
  steps=("Make an image", ["Open tinybots.net/artbot and go to Create.", "Pick a model from the ones volunteers are serving.", "Write your prompt and generate. Your image appears when a worker picks up the job."])),
]

# ---------- Free API ----------
E += [
 dict(id="ai-horde-text-api", n="AI Horde text API", k="api", tag="anonymous key", sub="volunteer GPUs",
  d="Free text generation with no account. Send the anonymous key 0000000000 and pick any model volunteers are serving.",
  w="AI Horde is run by Haidra, a volunteer non profit, and paid for by public donations and NLnet. " + HORDE_NOTE + " On " + CHECKED + " the online text list included Gemma 4 31B it heretic, Cydonia 24B v4.3 heretic and L3 8B Stheno v3.2. Jobs are async: you submit, then poll for the result. There is also an OpenAI style chat endpoint.",
  u="https://aihorde.net/api/", ul="Open the API docs",
  f=[["Price","$0"],["Key","0000000000 anonymous"],["Faster queue","Register free, no email, earn kudos"],["Job life","20 minutes"]],
  links=[["Live text model list","https://aihorde.net/api/v2/status/models?type=text"],["Get a free key","https://aihorde.net/register"]],
  code=("curl, submit then poll", "bash",
   "# 1. submit a job\ncurl -s https://aihorde.net/api/v2/generate/text/async \\\n  -H 'apikey: 0000000000' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"prompt\": \"Write a two line poem about rain.\", \"params\": {\"max_length\": 120}}'\n\n# 2. use the id it returns\ncurl -s https://aihorde.net/api/v2/generate/text/status/YOUR_JOB_ID")),
 dict(id="ai-horde-image-api", n="AI Horde image API", k="api", tag="anonymous key", sub="volunteer GPUs",
  d="Free image generation over an API, on the same volunteer network. The anonymous key works here too.",
  w=HORDE_NOTE + " On " + CHECKED + " the online image list included WAI NSFW illustrious SDXL, Juggernaut XL, CyberRealistic Pony and Z Image Turbo. Registering a free key, which needs no email, gives you more priority and higher resolutions.",
  u="https://aihorde.net/api/", ul="Open the API docs",
  f=[["Price","$0"],["Key","0000000000 anonymous"],["Faster queue","Register free, no email"],["Job life","20 minutes"]],
  links=[["Live image model list","https://aihorde.net/api/v2/status/models?type=image"],["Get a free key","https://aihorde.net/register"]],
  code=("curl, submit then poll", "bash",
   "# 1. submit a job\ncurl -s https://aihorde.net/api/v2/generate/async \\\n  -H 'apikey: 0000000000' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"prompt\": \"a lighthouse in a storm, oil painting\"}'\n\n# 2. use the id it returns\ncurl -s https://aihorde.net/api/v2/generate/status/YOUR_JOB_ID")),
]

# ---------- Local ----------
for s in LOCAL:
    p = parse(s)
    lic = p["license"]
    f = [["GPU memory", p["tier"] if p["tier"] != "Big rig" else "Big rig, multi GPU"], ["Weights", "Hugging Face"], ["License", lic if lic else "See the model card"], ["Runs in", "LM Studio, Ollama"]]
    E.append(dict(id=s, n=p["name"], k="local", tag=p["tier"], sub="free & offline", vr=p["vr"],
      d=p["desc"], w=p["desc"] + " Open weights you download and run on your own machine, so nothing you type leaves your PC." + ((" The model card lists the license as " + lic + ".") if lic else " Check the model card for the license."),
      u="https://huggingface.co/" + p["repo"], ul="Open on Hugging Face", repo=p["repo"], f=f,
      steps=("LM Studio", ["Open LM Studio and go to Discover.", "Search for " + p["name"] + ".", "Download a GGUF quant of it.", "Load it and start a chat."]),
      code=("Ollama", "bash", p["ollama"]),
      note=p["onote"] + " If that id does not load, use the same ollama run hf.co/<org>/<repo> form with a GGUF repo of this model."))

# ---------- Hosted ----------
def num(x):
    try: return float(x.replace("$",""))
    except: return 99
for m in HOSTED:
    rows = m["rows"]
    best = min(rows, key=lambda r: num(r[3]))
    hosts = [dict(h=r[0], a=r[1], id=r[2], i=r[3], o=r[4], c=r[5], src=r[6]) for r in rows]
    f = [["Cheapest host", best[0]], ["Price per 1M", best[3] + " in · " + best[4] + " out"], ["Context", best[5]], ["Hosts listed", str(len(rows))]]
    e = dict(id=m["slug"], n=m["name"], k="hosted", tag=best[3] + " / " + best[4], sub="per 1M in / out", pin=num(best[3]), prov=best[0],
      d=m["card"], w=m["desc"], u=m["button"][1], ul=m["button"][0], f=f, hosts=hosts, cheapest=m["cheapest"],
      code=(m["snippet_title"] + ", OpenAI compatible", "python",
        "from openai import OpenAI\n\nclient = OpenAI(\n    base_url=\"%s\",\n    api_key=\"YOUR_%s\",\n)\nr = client.chat.completions.create(\n    model=\"%s\",\n    messages=[{\"role\": \"user\", \"content\": \"Hello\"}],\n)\nprint(r.choices[0].message.content)" % (m["base"], m["key"], m["model_id"])))
    if m.get("weights"): e["links"] = [["Open weights on Hugging Face", m["weights"]]]
    E.append(e)

# ---------- Image ----------
IMG_STEPS = lambda fn: ("ComfyUI or Forge", ["Download " + fn + " from the link.", "Put it in ComfyUI/models/checkpoints, or models/Stable-diffusion in Forge.", "Pick it in the checkpoint loader and write your prompt.", "Running it yourself means no hosted content filter in the way."])
E += [
 dict(id="noobai-xl-1-1", n="NoobAI XL 1.1", k="image", tag="18+ tagged", sub="anime, 7.11 GB", adult=1,
  d="Anime checkpoint trained from Illustrious XL on the full Danbooru and e621 sets. Hugging Face tags it not for all audiences.",
  w="Laxhar Dream Lab's NoobAI XL 1.1, an image model built on Illustrious XL and trained on the latest full Danbooru and e621 datasets with native tag captions. The repo carries the Hugging Face not for all audiences tag. License: fair ai public license 1.0 sd with extra terms on the card.",
  u="https://huggingface.co/Laxhar/noobai-XL-1.1", ul="Open on Hugging Face", repo="Laxhar/noobai-XL-1.1",
  f=[["Style","Anime, tag prompts"],["File","7.11 GB safetensors"],["Base","Illustrious XL"],["License","FAIPL 1.0 SD"]],
  steps=IMG_STEPS("NoobAI-XL-v1.1.safetensors")),
 dict(id="realvisxl-v5", n="RealVisXL V5.0", k="image", tag="photoreal", sub="SDXL, 6.94 GB", adult=1,
  d="A photoreal SDXL checkpoint. The card says it can produce SFW and NSFW images.",
  w="SG161222's RealVisXL V5.0 is aimed at photorealism. Its model card says it can produce SFW and NSFW images of decent quality. The fp16 file is 6.94 GB, with a 13.88 GB fp32 file too. License: openrail++.",
  u="https://huggingface.co/SG161222/RealVisXL_V5.0", ul="Open on Hugging Face", repo="SG161222/RealVisXL_V5.0",
  f=[["Style","Photoreal"],["File","6.94 GB fp16"],["Base","SDXL"],["License","openrail++"]],
  steps=IMG_STEPS("RealVisXL_V5.0_fp16.safetensors")),
 dict(id="animagine-xl-4", n="Animagine XL 4.0", k="image", tag="anime", sub="SDXL, 6.94 GB", adult=1,
  d="Anime SDXL checkpoint with rating tags from safe up to explicit, so you pick the level in the prompt.",
  w="Cagliostro Lab's Animagine XL 4.0, an anime model on SDXL. The card lists four rating tags you can put in the prompt: safe, sensitive, nsfw and explicit. It ships a regular and an optimized file, each 6.94 GB. License: openrail++.",
  u="https://huggingface.co/cagliostrolab/animagine-xl-4.0", ul="Open on Hugging Face", repo="cagliostrolab/animagine-xl-4.0",
  f=[["Style","Anime, tag prompts"],["File","6.94 GB"],["Base","SDXL"],["License","openrail++"]],
  steps=IMG_STEPS("animagine-xl-4.0-opt.safetensors")),
 dict(id="cyberrealistic-pony", n="CyberRealistic Pony v18", k="image", tag="realistic pony", sub="6.78 GB fp16", adult=1,
  d="Mixes Pony Diffusion's range with CyberRealistic's photoreal look. Uses Pony score tags.",
  w="CyberRealistic Pony blends Pony Diffusion with the realism of CyberRealistic, from cute to bold in the publisher's words. Version 18.0 is on Civitai as a 6.78 GB fp16 file and a 13.55 GB fp32 file. The publisher suggests DPM++ SDE Karras or DPM++ 2M Karras at 30 plus steps.",
  u="https://civitai.com/models/443821", ul="Open on Civitai",
  f=[["Style","Photoreal, Pony tags"],["File","6.78 GB fp16"],["Base","Pony"],["Steps","30+ suggested"]],
  steps=IMG_STEPS("CyberRealisticPony_V18.0_F16.safetensors")),
]

ORDER = {k[0]: i for i, k in enumerate(KINDS)}
assert len({e["id"] for e in E}) == len(E)

# ===================== Dec 2026 refresh: newest + free first =====================
for m in E:
    if m["k"] == "local" or m["k"] == "image": m["old"] = 1   # earlier picks, pages kept
    if m["k"] in ("web", "api", "local", "image"): m["free"] = 1

def gguf_local(id, n, repo, tier, vr, q4, base, lic, released, d, w, extra_f=None, steps=None, code=None, note=None, dl=None):
    f = [["Price", "Free download"], ["Q4_K_M file", q4], ["GPU memory", tier], ["License", lic]]
    if extra_f: f = extra_f
    return dict(id=id, n=n, k="local", tag=tier, sub="free download · " + released, vr=vr, free=1, new=1,
        d=d, w=w + " Base model: " + base + ". Published on Hugging Face " + released + ".",
        u="https://huggingface.co/" + repo, ul="Download on Hugging Face", repo=repo, f=f,
        steps=steps or ("LM Studio", ["Open LM Studio and go to Discover.", "Paste " + repo + " in the search.", "Download the Q4_K_M file, or a smaller quant if your GPU is tight.", "Load it and start chatting. Nothing leaves your PC."]),
        code=code or ("Ollama", "bash", "ollama run hf.co/" + repo + ":Q4_K_M"),
        note=note or "The GPU tier is a guide: the file should fit in your graphics memory with a little room to spare. Smaller quants in the same repo fit smaller cards.")

NEW_LOCAL = [
 gguf_local("lfm3-1-7b-uncensored", "LFM3 1.7B Uncensored", "AtomicChat/LFM3-1.7B-Uncensored-GGUF", "4 GB", 4, "1.13 GB", "LiquidAI/LFM3-1.7B", "other, see card", "27 Oct 2026",
   "Tiny and fast. A 1.13 GB file, so it runs on almost any laptop.",
   "Atomic Chat's safety ablated GGUF of Liquid AI's LFM3 1.7B. The card says a refusal direction was projected out and baked into the weights."),
 gguf_local("deepseek-v4-pro-qwen3-5-9b-heretic-local", "DeepSeek V4 Pro Qwen3.5 9B Heretic", "Mungert/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF", "8 GB", 8, "6.19 GB", "Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B", "apache-2.0", "12 Nov 2026",
   "A 9B DeepSeek V4 Pro distill with refusals stripped by Heretic. Runs on an 8 GB card.",
   "GGUF builds of xtools-at's decensored DeepSeek V4 Pro Qwen3.5 9B, made with the Heretic tool. The same model is also in the paid API list if you would rather not run it yourself."),
 gguf_local("ternary-bonsai-2-5-27b-uncensored", "Ternary Bonsai 2.5 27B Uncensored", "AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF", "8 GB", 8, "5.99 GB (PTQ1_0)", "prism-ml/Ternary-Bonsai-2.5-27B-GGUF", "apache-2.0", "24 Nov 2026",
   "A 27B model squeezed into one 5.99 GB ternary file. Needs the PrismML llama.cpp fork.",
   "A standalone 5.99 GB PTQ1_0 GGUF of Ternary Bonsai 2.5 27B with the refusal projection baked into the ternary codes. The card says the compact file scored 81.2% on MMLU.",
   extra_f=[["Price","Free download"],["File","5.99 GB PTQ1_0"],["GPU memory","8 GB"],["Runs in","PrismML llama.cpp fork"]],
   steps=("Run it", ["Build or download PrismML's llama.cpp fork, linked from the model card.", "Download Ternary-Bonsai-2.5-27B-Uncensored-PTQ1_0.gguf.", "Start llama-server or llama-cli with that file.", "Stock LM Studio and Ollama may not load this ternary format."]),
   code=("llama.cpp fork", "bash", "llama-server -m Ternary-Bonsai-2.5-27B-Uncensored-PTQ1_0.gguf"),
   note="Ternary files need the fork named on the model card."),
 gguf_local("gemma-4-12b-heretic", "Gemma 4 12B Heretic Abliterated", "culturerevolt/gemma-4-12b-heretic-abliterated-GGUF", "12 GB", 12, "7.38 GB", "Google gemma-4-12b-it", "apache-2.0 per card", "5 Jun 2026",
   "Google's Gemma 4 12B with refusals removed. Comes with a vision projector file.",
   "iMatrix GGUF quants of culturerevolt's Gemma 4 12B heretic abliterated. The card describes norm preserving directional ablation that strips refusals."),
 gguf_local("lfm2-5-24b-a2b-uncensored", "LFM2.5 24B A2B Uncensored", "AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF", "24 GB", 24, "15.36 GB", "LiquidAI/LFM2.5-24B-A2B", "other, see card", "9 Oct 2026",
   "A 24B mixture of experts with only about 2B active, so it stays quick. Over 1.6M downloads.",
   "Atomic Chat projected Liquid's refusal behaviour out of the original weights. It ships as six baked GGUF builds plus a 24 MB LoRA for quants you already have."),
 gguf_local("qwen3-8-27b-uncensored", "Qwen3.8 27B Uncensored", "JonathanColetti/Qwen3.8-27B-Uncensored-GGUF", "24 GB", 24, "16.81 GB", "Qwen/Qwen3.8-27B", "apache-2.0", "14 Aug 2026",
   "One of the most downloaded uncensored models right now, about 2M downloads. Keeps the MTP head for faster replies.",
   "Uncensored Qwen3.8 27B in GGUF with the multi token prediction head kept. The card is upfront that refusals are substantially reduced, not eliminated."),
 gguf_local("gemma-4-31b-heretic", "Gemma 4 31B Heretic", "mradermacher/Gemma-4-31B-Heretic-i1-GGUF", "24 GB", 24, "18.69 GB", "Luni/Gemma-4-31B-Heretic", "gemma", "21 Oct 2026",
   "The big Gemma 4 with refusals removed by Heretic. A vision model.",
   "Weighted imatrix quants of Luni's Gemma 4 31B Heretic. Vision projector files sit in the matching static repo."),
 gguf_local("qwen4-35b-a3b-heretic", "Qwen4 35B A3B Uncensored Heretic v3", "OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF", "48 GB+", 48, "n/a", "Qwen/Qwen4-35B-A3B", "apache-2.0", "4 Dec 2026",
   "The newest big Qwen, uncensored with Heretic and already over 1.1M downloads.",
   "An uncensored Qwen4 35B A3B made with a custom Heretic fork. The files include the official 7 Dec MTP update and match unsloth's quant sizes. The smallest full file is 24.91 GB (IQ2_S).",
   extra_f=[["Price","Free download"],["Smallest file","24.91 GB IQ2_S"],["GPU memory","48 GB+"],["License","apache-2.0"]],
   code=("Ollama", "bash", "ollama run hf.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF:IQ2_S")),
 gguf_local("deepseek-v4-1-flash-1214-uncensored", "DeepSeek V4.1 Flash 1214 Uncensored", "AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF", "Server", 999, "n/a", "deepseek-ai/DeepSeek-V4.1-Flash-1214", "mit", "14 Dec 2026",
   "The newest DeepSeek, released 14 Dec, uncensored. Text and images. Server sized.",
   "Atomic Chat's uncensored GGUF of DeepSeek V4.1 Flash 1214. The smallest full build is 222.88 GB, so this is for servers or very big rigs. Too big? The free API pick from Unlid serves the same 1214 model.",
   extra_f=[["Price","Free download"],["Smallest build","222.88 GB"],["GPU memory","Server, 220 GB+"],["License","mit"]],
   steps=("Run it", ["Read the guide linked on the model card.", "Download one full build, every part file.", "Load it in llama.cpp or the Atomic Chat app, as the card says."]),
   code=("llama.cpp", "bash", "llama-server -m DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-00001-of-00007.gguf"),
   note="Point llama.cpp at the first part file and it loads the rest."),
]

NEW_WEB = [
 dict(id="venice-free-plan", n="Venice free plan", k="web", tag="free · sign-up", sub="10 text prompts a day", free=1, new=1,
  d="Venice's free plan: 10 text and 15 image prompts a day on its base models. Needs a free account.",
  w="Venice is a private AI chat. Its pricing page lists a $0 Free plan with base AI models, 10 text prompts per day, 15 image prompts per day and API access paid with credits. Dolphin's model card says Dolphin Mistral 24B Venice Edition went live on Venice as Venice Uncensored.",
  u="https://venice.ai/pricing", ul="See the free plan",
  f=[["Price","$0"],["Sign-up","Free account"],["Text","10 prompts a day"],["Images","15 prompts a day"]],
  steps=("Start chatting", ["Open venice.ai and sign up for free.", "Pick a base model in the chat.", "You get 10 text prompts a day on the free plan."])),
]

NEW_API = [
 dict(id="unlid-deepseek-v4-1-flash-free", n="DeepSeek V4.1 Flash 1214 Abliterated (Free)", k="api", tag="free tier", sub="15 requests a day", free=1, new=1,
  d="The newest DeepSeek, abliterated and free to call. 15 requests a day with no card, OpenAI compatible.",
  w="Unlid serves this refusal reduced DeepSeek V4.1 Flash 1214 under the model id deepseek-v4.1-flash-abliterated:free. Its page says it is free to call, released 14 Dec 2026, with reasoning, tools and streaming. Tier 0 gives 15 requests a day at 2 per minute, 16K context and 1,024 max output tokens, no card required. Tier 1, after $5 of lifetime top-ups, gives 50 a day. Limits reset at 00:00 UTC. You need an Unlid account for the key.",
  u="https://unlid.ai/models/deepseek-v4.1-flash-abliterated%3Afree", ul="Open on Unlid",
  f=[["Price","$0, no card"],["Free limit","15 requests a day"],["Context","16K on the free tier"],["Released","14 Dec 2026"]],
  links=[["Unlid API docs","https://unlid.ai/docs"]],
  code=("Unlid, OpenAI compatible", "python",
   "from openai import OpenAI\n\nclient = OpenAI(\n    base_url=\"https://api.unlid.ai/v1\",\n    api_key=\"YOUR_UNLID_KEY\",  # starts with ul-\n)\nr = client.chat.completions.create(\n    model=\"deepseek-v4.1-flash-abliterated:free\",\n    messages=[{\"role\": \"user\", \"content\": \"Hello\"}],\n    max_tokens=1024,\n)\nprint(r.choices[0].message.content)")),
]

def img(id, n, repo, tag, sub, d, w, f, fn, adult=1):
    return dict(id=id, n=n, k="image", tag=tag, sub=sub, d=d, w=w, u="https://huggingface.co/" + repo, ul="Download on Hugging Face", repo=repo, f=f, adult=adult, free=1, new=1,
        steps=("ComfyUI", ["Download " + fn + " from the repo.", "GGUF files need the ComfyUI-GGUF custom node; safetensors go in models/diffusion_models or checkpoints as the card says.", "Load it with the matching text encoder and VAE from the base model.", "Running it yourself means no hosted content filter."]))
NEW_IMG = [
 img("qwen-image-2-1-uncensored-omni", "Qwen Image 2.1 Uncensored Omni", "chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized", "free · 4.47 GB", "Nov 2026",
   "Uncensored Qwen Image 2.1 for text to image and image editing. Q4 GGUF is 4.47 GB. About 1.47M downloads.",
   "ChatR Labs' Uncensored Omni adapter merged into Qwen Image 2.1 at weight 1.0, shipped as quantized transformer weights: GGUF from Q4_0 up to BF16, plus NF4, NVFP4 and FP8 builds. Published 3 Nov 2026.",
   [["Price","Free download"],["Smallest GGUF","4.2 GB Q4_0"],["Q4_K_M","4.47 GB"],["Does","Text to image, editing"]], "qwen-image-2.1-step90000-Q4_K_M.gguf"),
 img("z-image-turbo-nsfw-v2", "Z Image Turbo NSFW v2", "lesliemore/z-image-turbo-nsfw-v2-GGUF", "free · 18+", "7.22 GB Q8_0",
   "An NSFW finetune of Z Image Turbo in one 7.22 GB GGUF. Turbo means few steps, so it is quick.",
   "A Q8_0 GGUF conversion of tewea's z_image_turbo_bf16_nsfw v2, made with city96's ComfyUI-GGUF tools. The card says the base is an NSFW finetune of Z Image Turbo, adults only. License apache-2.0.",
   [["Price","Free download"],["File","7.22 GB Q8_0"],["Base","Z Image Turbo"],["License","apache-2.0"]], "z_image_nsfw_v2-Q8_0.gguf"),
 img("krea-2-nsfw-uncensored", "Krea 2 NSFW Uncensored Complete", "Quiho/Krea2_NSFW_Uncensored_Complete", "free · 18+", "all files in one repo",
   "A Krea 2 Turbo mix plus an abliterated text encoder and VAE, all in one repo. Tagged not for all audiences.",
   "Built on krea/Krea-2-Turbo. The repo holds a 13.49 GB FP8 Moody Krea2 Mix v3 model, a 4.83 GB abliterated Qwen3 VL 4B text encoder for ComfyUI and a 0.25 GB VAE. License apache-2.0.",
   [["Price","Free download"],["Model","13.49 GB FP8"],["Text encoder","4.83 GB, abliterated"],["Base","Krea 2 Turbo"]], "moodyKrea2Mix_v3-Global-FP8.safetensors"),
]

E = NEW_WEB[:0] + [m for m in E if m["k"] == "web"] + NEW_WEB + NEW_API + [m for m in E if m["k"] == "api"] + NEW_LOCAL + [m for m in E if m["k"] == "local"] + NEW_IMG + [m for m in E if m["k"] == "image"] + [m for m in E if m["k"] == "hosted"]
KINDS = [
  ("web",    "Free chat",       "Open a tab and type"),
  ("api",    "Free API",        "Free tiers and no-key options"),
  ("local",  "Free download",   "Newest models for your GPU"),
  ("image",  "Free image models","Uncensored checkpoints to download"),
  ("hosted", "Paid API",        "No GPU, pay per token"),
]
assert len({e["id"] for e in E}) == len(E)

# ===================== 16 Dec 2026 additions: more free chats, APIs, downloads, image =====================
def web_chat(id, n, tag, sub, d, w, u, ul, f, steps, links=None):
    e = dict(id=id, n=n, k="web", tag=tag, sub=sub, free=1, new=1, d=d, w=w, u=u, ul=ul, f=f, steps=steps)
    if links: e["links"] = links
    return e

ADD_WEB = [
 web_chat("unrestrictable-chat", "Unrestrictable chat", "no sign-up", "5 free turns a day",
  "Browser chat on uncensored and abliterated models, no account. 205 of its chat models answer 5 free turns a day without sign-up.",
  "Unrestrictable is a browser chat built on abliterated and uncensored open weight models. Its chat page says 338 of the site's 349 models are in the chat, and 205 of them answer 5 turns a day free with no sign-up, with a human check instead of a login. Free models it names include GLM 5.3 Uncensored, GLM 5.3 Flash Abliterated and DeepSeek V4.1 Flash Abliterated. After the free turns, paid use runs on prepaid credit.",
  "https://unrestrictable.ai/chat", "Open Unrestrictable",
  [["Price","$0 for free turns"],["Sign-up","None, human check only"],["Free limit","5 turns a day"],["Free models","205 of 338 in chat"]],
  ("Start chatting", ["Open unrestrictable.ai/chat.", "Pick a model from the model picker, such as DeepSeek V4.1 Flash Abliterated.", "Pass the human check if it asks.", "Send your message. You get 5 free turns a day."])),
 web_chat("nokeep", "nokeep", "no sign-up", "chat, images, video",
  "Private AI with chat, characters, images and short video clips. Free every day with no sign-up or card, and chats stay in your browser.",
  "nokeep calls itself private AI for chat, images and video, and says it is uncensored across chat, images and video. Its pricing page lists a $0 free plan with no sign-up or card: unlimited chat under fair use, 10 images a day and 1 clip a day. The FAQ says an image edit counts as one of the 10 free images, free use covers about 10 minutes of character calls a day, and the daily video clip lasts while the free supply does. Paid plans start at $15 a month.",
  "https://nokeep.ai/", "Open nokeep",
  [["Price","$0 free plan"],["Sign-up","None"],["Images","10 a day free"],["Video","1 clip a day free"]],
  ("Start creating", ["Open nokeep.ai and press Start free.", "Type in the chat box, or ask it for a picture or a clip.", "Free use gives unlimited chat under fair use, 10 images and 1 clip a day."])),
 web_chat("notrack-ai", "NoTrack", "no sign-up", "free, anonymous",
  "Free uncensored AI chat with no account and no tracking. Works in the browser and in its Android and iOS apps.",
  "NoTrack describes itself as a free, private, uncensored AI chat that works in the browser and in Android and iOS apps, in 46 languages. Its FAQ says there is no account to create, no sign-up for the free plan, and that it is an uncensored AI for adults 18+. Paid plans, Plus and Pro, add longer memory and no waiting.",
  "https://notrack.ai/", "Open NoTrack",
  [["Price","$0 free plan"],["Sign-up","None"],["Languages","46"],["Apps","Web, Android, iOS"]],
  ("Start chatting", ["Open notrack.ai.", "Type your question in the chat box on the page.", "No account is needed for the free plan."])),
 web_chat("unlimited-ai-chat", "Unlimited AI Chat", "no login", "free forever",
  "Uncensored chat and roleplay that opens without login. The site says it is free forever, with no card and no premium tier.",
  "Unlimited AI Chat says it removes restrictions and is completely free with no login required. Its feature list says Forever Free, access all features without payment, no credit card and no premium tiers, and no login required. The chat itself runs at app.unlimitedai.chat, which also offers characters and stories.",
  "https://app.unlimitedai.chat/", "Open Unlimited AI Chat",
  [["Price","$0, site says forever free"],["Sign-up","None"],["Card","Not required"],["Good for","Chat and roleplay"]],
  ("Start chatting", ["Open app.unlimitedai.chat.", "Start a new chat or pick a character.", "No login is needed to chat."])),
 web_chat("myuncensored-character-ai", "My Uncensored character AI", "no login", "character chat",
  "Character chat with no login or sign-up. Describe who you want to talk to in one line and start.",
  "My Uncensored is a character AI that says no login or sign up, just describe them and start. Its page says the free chat needs no account, there is no card and no tokens to buy, and optional paid plans remove ads and lift limits on photos, voice and memory. Every character is treated as an adult.",
  "https://myuncensored.ai/", "Open My Uncensored",
  [["Price","$0 free chat"],["Sign-up","None"],["Good for","Character chat and roleplay"],["Paid plans","Optional, remove ads"]],
  ("Start a character", ["Open myuncensored.ai.", "Write one line about who you want to talk to, such as a tired detective.", "Send it and the chat starts. No account needed."])),
 web_chat("superbot", "Superbot", "no sign-up", "guest chat",
  "Uncensored chatbot you can open free in the browser with no sign-up. Guests can also make one picture.",
  "Superbot's page says it is an uncensored AI chatbot you can open free in the browser, with no sign up and nothing to install. Its table says guests can chat and make one picture, the free plan has a daily limit, and video needs a paid plan. Chats are kept on superbot's servers.",
  "https://uncensoredsuperbot.com/", "Open Superbot",
  [["Price","$0 guest chat"],["Sign-up","None for guests"],["Pictures","One as a guest"],["Video","Paid plan"]],
  ("Start chatting", ["Open uncensoredsuperbot.com.", "Type a question in the box and send it, and the chat opens with it.", "Guests chat free with a daily limit on the free plan."])),
 web_chat("uncensored-chat", "Uncensored Chat, uncensored.chat", "free start", "2,000 chat tokens",
  "Character chat with 1000+ AI characters. Starts free with 2,000 chat tokens and no credit card.",
  "uncensored.chat calls itself a free AI like ChatGPT with no restrictions. Its page says start free with 2,000 chat tokens, no filters, no credit card, and offers 1000+ AI characters you can explore or create. It says chats auto delete after 24 hours. Upgrades start from $9.",
  "https://uncensored.chat/", "Open uncensored.chat",
  [["Price","$0 to start"],["Free start","2,000 chat tokens"],["Characters","1000+"],["History","Auto deleted after 24h"]],
  ("Start chatting", ["Open uncensored.chat.", "Pick a character from Explore Characters or start a new chat.", "You start with 2,000 free chat tokens."])),
 web_chat("unbottled-ai", "unbottled.ai", "no account", "20 free credits a month",
  "Pick from 141 models, uncensored, open and mainstream. Guests get 20 free credits a month with no account.",
  "unbottled.ai lists 141 models across uncensored, open and mainstream tiers that you can switch per conversation. Its pricing page says no account gets 20 free credits a month, a free account gets 40, and an account plus newsletter gets 90, with no card.",
  "https://unbottled.ai/", "Open unbottled.ai",
  [["Price","$0 guest credits"],["Sign-up","None for 20 credits"],["Free credits","20 a month, guest"],["Models","141"]],
  ("Start chatting", ["Open unbottled.ai and press Start chatting.", "Pick an uncensored model from the list.", "Guests get 20 free credits a month."])),
 web_chat("gemma-4-31b-abliterated-space", "Gemma 4 31B Abliterated Space", "HF Space", "no sign-in",
  "A public Hugging Face Space running huihui-ai's abliterated Gemma 4 31B on free ZeroGPU hardware.",
  "This Gradio Space by markpaulm runs huihui-ai/Huihui-gemma-4-31B-it-abliterated, an uncensored abliterated version of Google's Gemma 4 31B, loaded in 4 bit NF4 on ZeroGPU. The Space was running on " + CHECKED + ". Free visitors share the ZeroGPU daily quota, so long chats can hit the limit. It also serves an OpenAI compatible API.",
  "https://huggingface.co/spaces/markpaulm/gemma-4-31B-it-abliterated", "Open the Space",
  [["Price","$0"],["Sign-in","None needed to open"],["Runs on","Hugging Face ZeroGPU"],["Model","Gemma 4 31B abliterated"]],
  ("Start chatting", ["Open the Space page on Hugging Face.", "Type in the chat box.", "Keep replies short if you hit the free ZeroGPU quota."])),
 web_chat("qwen3-8-27b-uncensored-demo", "Qwen3.8 27B Uncensored Demo", "HF Space", "text and images",
  "JonathanColetti's public demo Space for the uncensored Qwen3.8 27B. Chat with text and attach images.",
  "A Gradio Space that serves JonathanColetti/Qwen3.8-27B-Uncensored in bf16 on ZeroGPU, with text and image input. Its card says refusal behaviour has been substantially reduced, not eliminated. The Space sets reasoning effort to off by default, because thinking can use up the reply budget. It was running on " + CHECKED + ".",
  "https://huggingface.co/spaces/JonathanColetti/Qwen3.8-27B-Uncensored-Demo", "Open the Space",
  [["Price","$0"],["Input","Text and images"],["Runs on","Hugging Face ZeroGPU"],["Model","Qwen3.8 27B uncensored"]],
  ("Start chatting", ["Open the Space page on Hugging Face.", "Type a message, or attach an image.", "Leave reasoning effort off for fuller answers."])),
 web_chat("perchance-ai-image-generator", "Perchance AI Image Generator", "no sign-up", "images",
  "Make images in the browser. Perchance titles the page free, no sign-up and unlimited.",
  "A Perchance image generator page. Perchance titles it AI Image Generator, free, no sign-up, unlimited. Nothing to install and no account.",
  "https://perchance.org/ai-text-to-image-generator", "Open Perchance Image Generator",
  [["Price","$0"],["Sign-up","None"],["Limit","Perchance says unlimited"],["Good for","Quick images"]],
  ("Make an image", ["Open perchance.org/ai-text-to-image-generator.", "Write your prompt and pick a style.", "Generate. Nothing to install and no login."])),
]

def free_api(id, n, tag, sub, d, w, u, ul, f, code, links=None):
    e = dict(id=id, n=n, k="api", tag=tag, sub=sub, free=1, new=1, d=d, w=w, u=u, ul=ul, f=f, code=code)
    if links: e["links"] = links
    return e

ADD_API = [
 free_api("apisfreellm-free-ai", "APIsFreeLLM free-ai", "no key", "10K requests a day",
  "A free uncensored API with no key, no account and no payment. OpenAI compatible, 10,000 requests a day per address.",
  "APIsFreeLLM serves free-ai, which it describes as an open weight chat model of about 35 billion parameters with an uncensored fine tune, running on its own GPU servers. It says there is no key, no account, no payment and no trial that ends, and if a library insists on a key any string such as free works. Limits per address are 10,000 requests or 10,000,000 tokens a day, whichever comes first, resetting at 00:00 UTC. A keyless test call on " + CHECKED + " answered normally.",
  "https://apisfreellm.com/", "Open APIsFreeLLM",
  [["Price","$0, no key"],["Daily limit","10K requests or 10M tokens"],["Context","32K"],["Model","free-ai, about 35B"]],
  ("curl, no key", "bash", "curl -s https://api.apisfreellm.com/v1/chat/completions \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"model\": \"free-ai\", \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]}'")),
 free_api("inferway-qwen4-35b-a3b-uncensored", "Qwen4 35B A3B Uncensored on Inferway", "free tier", "2M tokens a day",
  "The newest big Qwen, uncensored, with 2,000,000 free tokens a day on a registered free Inferway account.",
  "Inferway lists Qwen4 35B-A3B Uncensored as live under the id qwen/qwen4-35b-a3b-uncensored, with 1M context, image input, streaming and tool calling. Registered free accounts get up to 2,000,000 token equivalents a day on this model, reset at 00:00 UTC. The anonymous playground on the page, with no key, gets 500,000 tokens per rolling 24 hours per IP. Paid use after that is $0.048 in and $0.288 out per 1M tokens.",
  "https://inferway.ai/model/qwen4-35b-a3b-uncensored", "Open on Inferway",
  [["Price","$0 free tier"],["Free limit","2M tokens a day"],["No key","500K tokens per 24h in playground"],["Context","1M"]],
  ("Inferway, OpenAI compatible", "python", "from openai import OpenAI\n\nclient = OpenAI(\n    base_url=\"https://api.inferway.ai/v1\",\n    api_key=\"YOUR_INFERWAY_KEY\",\n)\nr = client.chat.completions.create(\n    model=\"qwen/qwen4-35b-a3b-uncensored\",\n    messages=[{\"role\": \"user\", \"content\": \"Hello\"}],\n)\nprint(r.choices[0].message.content)"),
  links=[["Inferway models and pricing","https://inferway.ai/models"]]),
 free_api("inferway-qwen3-8-27b-uncensored", "Qwen3.8 27B Uncensored on Inferway", "free tier", "600K tokens a day",
  "Dense 27B Qwen 3.8, uncensored, with 600,000 free tokens a day on a registered free Inferway account.",
  "Inferway lists Qwen3.8 27B Uncensored as live under the id inferway/qwen3.8-27b-uncensored, with 256K context. Registered free accounts get up to 600,000 token equivalents a day on this model, reset at 00:00 UTC, and the anonymous playground gets 500,000 tokens per rolling 24 hours per IP. Paid use after that is $0.35 in and $2.10 out per 1M tokens.",
  "https://inferway.ai/model/qwen3.8-27b-uncensored", "Open on Inferway",
  [["Price","$0 free tier"],["Free limit","600K tokens a day"],["No key","500K tokens per 24h in playground"],["Context","256K"]],
  ("Inferway, OpenAI compatible", "python", "from openai import OpenAI\n\nclient = OpenAI(\n    base_url=\"https://api.inferway.ai/v1\",\n    api_key=\"YOUR_INFERWAY_KEY\",\n)\nr = client.chat.completions.create(\n    model=\"inferway/qwen3.8-27b-uncensored\",\n    messages=[{\"role\": \"user\", \"content\": \"Hello\"}],\n)\nprint(r.choices[0].message.content)"),
  links=[["Inferway models and pricing","https://inferway.ai/models"]]),
 free_api("inferway-image-2-1-uncensored", "Image 2.1 Uncensored on Inferway", "free tier", "5 free images a day",
  "Text to image through an API. Each account can make up to 5 free standard size images a day.",
  "Inferway lists Image 2.1 Uncensored as live under the id inferway/image-2.1-uncensored, text to image in five standard sizes: 1024x1024, 1024x768, 768x1024, 1280x720 and 720x1280. It is billed per image at $0.012, and when the balance cannot cover an order, each account can generate up to 5 free standard size images per day, reset at 00:00 UTC. It works through the OpenAI compatible images route.",
  "https://inferway.ai/model/image-2.1-uncensored", "Open on Inferway",
  [["Price","$0 for 5 a day"],["Free limit","5 images a day"],["After that","$0.012 per image"],["Sizes","5 standard sizes"]],
  ("Inferway images, OpenAI compatible", "bash", "curl -s https://api.inferway.ai/v1/images/generations \\\n  -H \"Authorization: Bearer $INFERWAY_API_KEY\" \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"model\": \"inferway/image-2.1-uncensored\", \"prompt\": \"a lighthouse in a storm, oil painting\", \"size\": \"1024x1024\"}'")),
]

ADD_LOCAL = [
 gguf_local("nanbeige4-3-3b-abliterated", "Nanbeige4.3 3B Abliterated", "onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF", "4 GB", 4, "2.57 GB", "Nanbeige/Nanbeige4.3-3B", "apache-2.0", "9 Dec 2026",
   "A tiny looped 3B model, abliterated. The 2.57 GB Q4 file fits a 4 GB card.",
   "An abliterated GGUF of Nanbeige4.3 3B, a looped transformer with 4.17B total parameters. The card reports held out harmful refusals dropping from 32 of 32 to 0 of 32. It needs a llama.cpp build with nanbeige architecture support.",
   note="Needs a llama.cpp build with nanbeige support. The GPU tier is a guide: the file should fit in your graphics memory with a little room to spare."),
 gguf_local("deepseek-v4-pro-qwen3-5-4b-heretic", "DeepSeek V4 Pro Qwen3.5 4B Heretic", "mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF", "4 GB", 4, "2.78 GB", "Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B", "apache-2.0", "12 Nov 2026",
   "The smaller 4B sibling of the DeepSeek V4 Pro 9B Heretic, decensored with Heretic. About 737K downloads.",
   "Static GGUF quants by mradermacher of xtools-at's decensored DeepSeek V4 Pro Qwen3.5 4B, made with Heretic v2.0.0. A vision projector file is included for image input."),
 gguf_local("gemma-4-e4b-uncensored-aggressive", "Gemma 4 E4B Uncensored Aggressive", "HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive", "8 GB", 8, "5.34 GB", "google/gemma-4-e4b-it", "gemma", "2 Apr 2026",
   "Google's small Gemma 4 E4B with refusals removed, 5.34 GB at Q4. Popular on Sai's list too, with about 634K downloads.",
   "HauhauCS's aggressive uncensored build of Gemma 4 E4B instruct, a vision model. The card reports 0 of 465 refusals and says the aggressive variant may occasionally append short disclaimers."),
 gguf_local("ornith-1-5-9b-uncensored", "Ornith 1.5 9B Uncensored", "mradermacher/Ornith-1.5-9B-uncensored-GGUF", "8 GB", 8, "5.63 GB", "junafinity/Ornith-1.5-9B-uncensored", "apache-2.0", "20 Aug 2026",
   "An abliterated Ornith 1.5 9B with vision kept, about 2.4M downloads. Runs on an 8 GB card.",
   "GGUF quants by mradermacher of junafinity's abliterated Ornith 1.5 9B, made by VeriSafe.Live. The base card says the vision tower is preserved."),
 gguf_local("minicpm5-15b-a2-5b-uncensored", "MiniCPM5 15B A2.5B Uncensored", "AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF", "12 GB", 12, "9.30 GB (AD-Q4_K_M)", "OpenBMB MiniCPM5 15B A2.5B", "apache-2.0", "3 Dec 2026",
   "A 15B mixture of experts with about 2.5B active. Default 9.3 GB build, or 5.87 GB IQ3_XXS.",
   "Atomic Chat's modified version of OpenBMB's MiniCPM5 mixture of experts model, in GGUF. The card reports 22 refusals out of 456 allowed requests for AD-Q5_K_M, so refusals are reduced, not gone."),
 gguf_local("inkling-2-mini-uncensored", "Inkling 2 Mini Uncensored", "AtomicChat/Inkling-2-Mini-Uncensored-GGUF", "24 GB", 24, "16.53 GB (AD-Q4_K)", "thinkingmachines/Inkling-2-Mini", "apache-2.0", "20 Nov 2026",
   "Thinking Machines' Inkling 2 Mini, uncensored. A 26.4B mixture of experts with 3.4B active, text and image input. About 5M downloads.",
   "Atomic Chat's uncensored build of Inkling 2 Mini, with the refusal direction removed per layer and merged into the GGUF files. The card says it needs llama.cpp b12600 or newer with Inkling 2 loop architecture support.",
   extra_f=[["Price","Free download"],["AD-Q4_K file","16.53 GB"],["GPU memory","24 GB"],["License","apache-2.0"]],
   code=("llama.cpp b12600+", "bash", "llama-server -hf AtomicChat/Inkling-2-Mini-Uncensored-GGUF:AD-Q4_K"),
   note="Needs llama.cpp b12600 or newer. The GPU tier is a guide: the file should fit in your graphics memory with a little room to spare."),
 gguf_local("gemma-4-26b-a4b-ultra-uncensored", "Gemma 4 26B A4B Ultra Uncensored", "llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF", "24 GB", 24, "16.80 GB", "google/gemma-4-26B-A4B-it", "apache-2.0 per repo", "7 Apr 2026",
   "Gemma 4 26B A4B mixture of experts, decensored with Heretic. The card reports 97% fewer refusals.",
   "llmfan46's decensored Gemma 4 26B A4B instruct, made with Heretic v1.2.0 and arbitrary rank ablation. The card reports 3 of 100 refusals against 100 of 100 for the original. Listed on Sai's site as a 16 GB pick with RAM offload."),
]

ADD_IMG = [
 img("chatrxl-uncensored", "ChatrXL Uncensored", "chatrlabs/ChatrXL-Uncensored", "free · 18+", "6.94 GB SDXL",
   "Two standalone SDXL and Pony family checkpoints from ChatR Labs, a 20 step quality build and an 8 step DMD2 fast build.",
   "ChatR Labs' ChatrXL Uncensored, two complete FP16 checkpoints with the VAE and both text encoders included. The card says the release adds no prompt filter or output safety checker, and tags it not for all audiences. Published 25 Nov 2026.",
   [["Price","Free download"],["File","6.94 GB FP16 each"],["Builds","20 step, 8 step DMD2"],["Family","SDXL, Pony"]], "chatrxl-uncensored-fp16.safetensors"),
 img("noct-q-qwen-image-2-1", "Noct Q Qwen Image 2.1 Uncensored", "Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1", "free · 18+", "7.26 GB int8",
   "A photoreal uncensored merge of Qwen Image 2.1 that also edits images. About 192K downloads.",
   "Noctaluna's Noct Q, a merge on Qwen/Qwen-Image-2.1 shipped as 7.26 GB int8 files for ComfyUI. The card says V4 renders explicit scenes as asked three times as often as V3, and the same files do image editing. Tagged not for all audiences. License qwen research.",
   [["Price","Free download"],["File","7.26 GB int8, V4"],["Cards","8 to 12 GB per card"],["License","qwen research"]], "NoctQ_V4_int8_convrot.safetensors"),
 img("ltx-2-5-uncensored-video", "LTX 2.5 Uncensored Turbo v1.1", "ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8", "video · 18+", "14.18 GB Q4_K_M",
   "An uncensored video model: LTX Video 2.5 with NSFW and speed LoRAs baked in. Text, image and audio to video.",
   "ChrisColeTech's LTX Video 2.5 Extreme Uncensored Turbo v1.1, with the Eros10 NSFW LoRA, a DMD distilled LoRA and others merged in, plus an uncensored Gemma 4 12B text encoder. The repo has FP8 safetensors and GGUF builds from 14.18 GB Q4_K_M. Tagged not for all audiences. About 198K downloads.",
   [["Price","Free download"],["Smallest GGUF","14.18 GB Q4_K_M"],["Modes","Text, image, audio to video"],["Type","Video model"]], "split/diffusion_models/ltx25_uncensored_v1.1-Q4_K_M.gguf"),
]

E = ADD_WEB + [m for m in E if m["k"] == "web"] + ADD_API + [m for m in E if m["k"] == "api"] + ADD_LOCAL + [m for m in E if m["k"] == "local"] + ADD_IMG + [m for m in E if m["k"] == "image"] + [m for m in E if m["k"] == "hosted"]
assert len({e["id"] for e in E}) == len(E)

# ===================== 16 Dec 2026: Gemini desktop app (free app, not an uncensored model) =====================
GEMINI_DESKTOP = dict(id="gemini-desktop", n="Gemini Desktop", k="web", tag="Mac & Windows app", sub="desktop app, free download",
  free=1, new=1,
  d="Google's Gemini app for Mac and Windows. Summon it with a shortcut over any app, and on Mac, computer use now works on the free plan.",
  w="Gemini for desktop is Google's Gemini app for Windows and macOS. Press Alt + Space on Windows or Option + Space on Mac to open it over whatever you are working on. On Mac, computer use lets Gemini handle multi-step tasks across local files, desktop apps and the web in a background window, so your screen and cursor stay free. It launched in November for AI Plus, Pro and Ultra subscribers, and on 15 December 2026 Google made it free. Free computer use is in English for personal Google accounts, users 18 and over, in the US, India, Japan and Korea. The Mac app can also connect to Apple Mail, Notes, Reminders, Calendar and Messages, and can turn folders and notes into docs, decks, spreadsheets, PDFs and web apps. On Windows, Alt + G opens a mini chat over any app, and you can share a window or connect local folders. Windows needs Windows 10 or later, x64 or ARM64. Mac needs an Apple Silicon Mac on macOS Sequoia 15.0 or later. Sign in with your Google account and chat history and memory sync across desktop, web and mobile. Google notes that some features need a Google AI subscription.",
  u="https://gemini.google/desktop/", ul="Get Gemini Desktop",
  f=[["Price","Free download"],["Mac","Apple Silicon, macOS 15+"],["Windows","Windows 10 or later"],["Shortcut","Alt or Option + Space"]],
  steps=["Download and set up", [
    "Open gemini.google/desktop and click Download for macOS or Download for Windows.",
    "Install the app, then sign in with your Google account.",
    "Press Option + Space on Mac or Alt + Space on Windows to open Gemini over your work.",
    "On Mac, ask Gemini to handle a multi-step task with computer use. It runs in a background window while you keep working.",
    "On Windows, press Alt + G to open the mini chat over any app."]],
  links=[["Download for macOS","https://gemini.google/download/mac/"],["Download for Windows","https://gemini.google/download/windows/"]])
E = [GEMINI_DESKTOP] + E
assert len({e["id"] for e in E}) == len(E)

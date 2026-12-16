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

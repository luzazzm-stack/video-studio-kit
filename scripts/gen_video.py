# One command for every AI video model: installed on this computer (ComfyUI) or hosted (OpenRouter, Gemini, fal). Only Python, nothing to install.
#   gen_video.py --ways                            what can make AI video on this computer right now
#   gen_video.py --models [word] [--seconds 5]     models to choose from, with the price of one clip
#   gen_video.py out.mp4 "prompt" [--via comfy|openrouter|gemini|fal] [--model ID] [--image first.jpg] [--last last.jpg]
#                [--seconds 5] [--aspect 9:16] [--resolution 720p] [--seed 1] [--no-audio] [--pay-ok 0.50]
#   comfy:  --workflow my.json (any ComfyUI "API format" file; {{PROMPT}} {{NEG_PROMPT}} {{WIDTH}} {{HEIGHT}} {{FRAMES}} {{FPS}} {{STEPS}} {{SEED}} {{IMAGE}} {{OUT_PREFIX}} are filled in)
#           --files (which model files a model needs and where they go)   --size 768x448   --comfy http://127.0.0.1:8188
#   fal:    --input '{"resolution":"1080p"}' (extra fields of that model)
# PAID ways never start by themselves: the price is shown first, and the clip is made only with --pay-ok <most dollars>, after the user said yes.
import argparse, base64, json, mimetypes, os, platform, random, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import key, gemini_keys
OR, FAL, GEM = "https://openrouter.ai/api/v1", "https://queue.fal.run", "https://generativelanguage.googleapis.com/v1beta/"
# Ready ComfyUI workflows for open models (Wan, LTX, HunyuanVideo, MiniMax), MIT, same author as this kit
CATALOG = "https://raw.githubusercontent.com/luzazzm-stack/framely/main/catalog/"

p = argparse.ArgumentParser(); p.add_argument("out", nargs="?"); p.add_argument("prompt", nargs="?")
for f in ("ways", "no-audio", "files"): p.add_argument("--" + f, action="store_true")
p.add_argument("--models", nargs="?", const=""); p.add_argument("--via", choices=["comfy", "openrouter", "gemini", "fal"])
for f in ("model", "image", "last", "workflow", "size", "input", "resolution", "negative"): p.add_argument("--" + f)
p.add_argument("--seconds", type=int, default=5); p.add_argument("--aspect", default="9:16"); p.add_argument("--seed", type=int); p.add_argument("--steps", type=int)
p.add_argument("--pay-ok", type=float, default=0.0); p.add_argument("--comfy", default=os.environ.get("COMFYUI_URL", "http://127.0.0.1:8188"))
a = p.parse_args()

def http(url, body=None, head=None, raw=False, timeout=120):
    data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
    h = {"User-Agent": "video-studio-kit", **({"Content-Type": "application/json"} if isinstance(body, (dict, list)) else {}), **(head or {})}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, h), timeout=timeout) as r: b = r.read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"error {e.code} from {urllib.parse.urlsplit(url).netloc}: {re.sub(r'key=[^&]+', 'key=...', e.read().decode(errors='replace'))[:900]}")
    return b if raw else json.loads(b)

def data_url(f): return f"data:{mimetypes.guess_type(f)[0] or 'image/jpeg'};base64," + base64.b64encode(Path(f).read_bytes()).decode()
def save(b):
    if len(b) < 1000: raise SystemExit("error: the answer is not a video")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_bytes(b); print(f"ok {a.out} ({len(b)/1e6:.1f} MB)")
def pay(usd, what):
    price = f"about ${usd:.2f}" if usd is not None else "unknown, look it up on the model's page"
    print(f"{what}: price of this clip {price}", flush=True)
    if a.pay_ok <= 0 or (usd or 0) > a.pay_ok: print("NOT STARTED: ask the user, then run again with --pay-ok <most dollars>"); sys.exit(3)

# ---------- hosted: OpenRouter (one key, many models)
def or_models(): return http(OR + "/videos/models")["data"]
def or_price(m, sec, res=None, audio=True):  # dollars, or None when the model charges in another way (tokens)
    best = None
    for k, v in (m.get("pricing_skus") or {}).items():
        if "input" in k or "reference" in k or "minimum" in k or "megapixel" in k: continue
        if not re.search(r"second", k): continue
        n = float(v) / (100 if k.startswith("cents") else 1); tag = re.search(r"(\d+p|[124]k)$", k)
        score = (2 if tag and tag.group(1) == (res or "720p").lower() else -3 if tag else 0) + (1 if ("without_audio" in k) == (not audio) else 0)
        if best is None or score > best[0]: best = (score, n)
    return best[1] * sec if best else None

def openrouter():
    k = key("openrouter") or sys.exit("no OpenRouter key: put it in ~/.video-studio-kit/keys/openrouter.txt"); mid = a.model or "google/veo-3.1-lite"
    m = next((x for x in or_models() if x["id"] == mid), None) or sys.exit(f"{mid} is not in the list, see --models")
    d = m.get("supported_durations"); sec = a.seconds
    if d and sec not in d: sec = min((x for x in d if x > 0), key=lambda x: abs(x - sec)); print(f"{mid} has no {a.seconds} s clips, using {sec} s")
    res = a.resolution or next((r for r in ("1080p", "720p", "768p", "480p") if r in (m.get("supported_resolutions") or [])), None)
    if m.get("supported_aspect_ratios") and a.aspect not in m["supported_aspect_ratios"]: sys.exit(f"{mid} cannot do {a.aspect}, only {m['supported_aspect_ratios']}")
    pay(or_price(m, sec, res, not a.no_audio), f"{mid}, {sec} s, {res}")
    body = {"model": mid, "prompt": a.prompt, "duration": sec, "aspect_ratio": a.aspect, **({"resolution": res} if res else {})}
    if m.get("generate_audio"): body["generate_audio"] = not a.no_audio
    if a.seed is not None and m.get("seed"): body["seed"] = a.seed
    fr = [{"type": "image_url", "image_url": {"url": data_url(f)}, "frame_type": t} for f, t in ((a.image, "first_frame"), (a.last, "last_frame")) if f]
    if fr: body["frame_images"] = fr
    h = {"Authorization": "Bearer " + k}; j = http(OR + "/videos", body, h); print("started", j["id"], flush=True)
    while True:
        time.sleep(10); s = http(j.get("polling_url") or f"{OR}/videos/{j['id']}", None, h)
        if s["status"] == "completed": return save(http(f"{OR}/videos/{j['id']}/content?index=0", None, h, raw=True, timeout=600))
        if s["status"] in ("failed", "cancelled", "expired"): sys.exit(f"error: {s.get('error') or s['status']}")

# ---------- hosted: Google Veo with a Gemini key
def gemini():
    ks = gemini_keys() or sys.exit("no Gemini key: put it in ~/.video-studio-kit/keys/gemini.txt"); mid = a.model or "veo-3.1-fast-generate-preview"
    big = a.resolution in ("1080p", "4k"); sec = 8 if big else min((4, 6, 8), key=lambda x: abs(x - a.seconds))  # Veo makes 4, 6 or 8 s; 1080p and more only 8 s
    pay({"fast": .15, "lite": .08}.get(next((w for w in ("fast", "lite") if w in mid), ""), .40) * sec, f"{mid}, {sec} s")
    inst = {"prompt": a.prompt}
    if a.image: inst["image"] = {"bytesBase64Encoded": base64.b64encode(Path(a.image).read_bytes()).decode(), "mimeType": mimetypes.guess_type(a.image)[0] or "image/jpeg"}
    k = ks[-1][1]; op = http(f"{GEM}models/{mid}:predictLongRunning?key={k}", {"instances": [inst], "parameters": {"aspectRatio": a.aspect, "durationSeconds": sec, **({"resolution": a.resolution} if a.resolution else {})}}); print("started", flush=True)
    while True:
        time.sleep(10); s = http(f"{GEM}{op['name']}?key={k}")
        if s.get("done"):
            if "error" in s: sys.exit(f"error: {s['error']}")
            u = s["response"]["generateVideoResponse"]["generatedSamples"][0]["video"]["uri"]; return save(http(u + ("&" if "?" in u else "?") + "key=" + k, raw=True, timeout=600))

# ---------- hosted: fal.ai (any video model there)
def fal():
    k = key("fal") or sys.exit("no fal key: put it in ~/.video-studio-kit/keys/fal.txt"); a.model or sys.exit("name the model, for example --model fal-ai/ltx-2.3/text-to-video (list: fal.ai/models)")
    pay(None, a.model); h = {"Authorization": "Key " + k}; body = {"prompt": a.prompt, **({"image_url": data_url(a.image)} if a.image else {}), **json.loads(a.input or "{}")}
    j = http(f"{FAL}/{a.model}", body, h); print("started", j["request_id"], flush=True)
    while True:
        time.sleep(5); s = http(j["status_url"], None, h)
        if s["status"] == "COMPLETED":
            if s.get("error"): sys.exit(f"error: {s['error']}")
            r = http(j["response_url"], None, h); v = r.get("video") or (r.get("videos") or [None])[0]
            return save(http(v["url"] if isinstance(v, dict) else v, raw=True, timeout=600))

# ---------- on this computer: ComfyUI
def comfy_on():
    try: return http(a.comfy + "/api/system_stats", timeout=4)
    except (SystemExit, OSError, ValueError): return None
def catalog(): return http(CATALOG + "catalog.json")["models"]
def pick(vram=None):
    mode = "i2v" if a.image else "t2v"; ms = [m for m in catalog() if mode in m["modes"]]
    if a.model: ms = [m for m in ms if m["id"] == a.model] or sys.exit(f"{a.model} is not in the list for {mode}, see --models --via comfy")
    v = [(m, x) for m in ms for x in m["variants"] if mode in x["workflow"]]
    return v if a.model else sorted(v, key=lambda t: t[0]["id"] != "ltxv-098-2b-distilled"), mode

def comfy():
    st = comfy_on() or sys.exit(f"ComfyUI does not answer at {a.comfy}. Start it (python main.py --listen 127.0.0.1 --port 8188), or name another address with --comfy")
    w, h, frames, fps, steps = 768, 448, None, 24, a.steps or 20
    if a.workflow: wf = Path(a.workflow).read_text(encoding="utf-8")
    else:
        have = json.dumps(http(a.comfy + "/api/object_info", timeout=120)); opts, mode = pick(); ok = [(m, x) for m, x in opts if all(f["dest"].split("/", 1)[1] in have for f in x["files"])]
        if not ok: m, x = opts[0]; sys.exit(f"the files of {m['id']} are not in this ComfyUI. List them with: gen_video.py --files --model {m['id']}")
        m, x = ok[0]; D = x["defaults"]; w, h, fps, steps = D["width"], D["height"], D["fps"], a.steps or D["steps"]; print(f"model {m['id']} ({x['id']}), licence: {m['license']}", flush=True)
        if a.aspect in ("9:16", "3:4", "2:3") and w > h: w, h = h, w
        elif a.aspect == "1:1": w = h = int((w * h) ** .5) // 32 * 32
        wf = http(CATALOG + x["workflow"][mode], raw=True).decode()
    if a.size: w, h = (int(v) // 32 * 32 for v in a.size.lower().split("x"))
    frames = a.seconds * fps // 8 * 8 + 1; img = ""
    if a.image:
        b = uuid.uuid4().hex; f = Path(a.image)
        body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{uuid.uuid4().hex}{f.suffix}"\r\nContent-Type: application/octet-stream\r\n\r\n').encode() + f.read_bytes() + f"\r\n--{b}--\r\n".encode()
        r = http(a.comfy + "/api/upload/image", body, {"Content-Type": "multipart/form-data; boundary=" + b}); img = "/".join(x for x in (r.get("subfolder"), r["name"]) if x)
    val = {"PROMPT": a.prompt, "NEG_PROMPT": a.negative or "blurry, low quality, distorted, watermark, text", "WIDTH": w, "HEIGHT": h, "FRAMES": frames, "FPS": fps, "STEPS": steps,
           "SEED": a.seed if a.seed is not None else random.randrange(2**31), "IMAGE": img, "OUT_PREFIX": "kit_" + uuid.uuid4().hex[:8]}
    def fill(o):
        if isinstance(o, dict): return {k: fill(v) for k, v in o.items()}
        if isinstance(o, list): return [fill(v) for v in o]
        if not isinstance(o, str): return o
        one = re.fullmatch(r"\{\{(\w+)\}\}", o)  # a lone placeholder keeps its type (number stays number)
        if one and one.group(1) in val: return val[one.group(1)]
        return re.sub(r"\{\{(\w+)\}\}", lambda q: str(val.get(q.group(1), q.group(0))), o)
    g = fill(json.loads(wf)); g = g.get("prompt", g) if "nodes" not in g else sys.exit("this is a ComfyUI canvas file: export it again with 'Export (API)'")
    print(f"{w}x{h}, {frames} frames at {fps} fps, {steps} steps, seed {val['SEED']}", flush=True); t = time.time()
    r = http(a.comfy + "/api/prompt", {"prompt": g, "client_id": uuid.uuid4().hex}); pid = r["prompt_id"]
    if r.get("node_errors"): sys.exit(f"error: {json.dumps(r['node_errors'])[:900]}")
    while True:
        time.sleep(2); q = http(f"{a.comfy}/api/history/{pid}").get(pid)
        if not q: continue
        if q["status"].get("status_str") == "error": sys.exit("error: " + str([x[1].get("exception_message") for x in q["status"]["messages"] if x[0] == "execution_error"])[:900])
        fs = [f for o in q["outputs"].values() for v in o.values() if isinstance(v, list) for f in v if isinstance(f, dict) and str(f.get("filename", "")).lower().endswith((".mp4", ".webm", ".mov", ".mkv"))]
        if not fs: sys.exit("error: this workflow finished without a video (end it with a Save Video node)")
        f = fs[0]; print(f"made in {time.time() - t:.0f} s"); return save(http(a.comfy + "/api/view?" + urllib.parse.urlencode({x: f.get(x, "") for x in ("filename", "subfolder", "type")}), raw=True, timeout=600))

# ---------- what is possible here
def graphics():
    if shutil.which("nvidia-smi"):
        r = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip().splitlines()
        if r and "," in r[0]: n, m = r[0].rsplit(",", 1); return n.strip(), round(int(m) / 1024)
    if platform.system() == "Darwin" and platform.machine() == "arm64": return "Apple chip (shared memory)", round(int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2**30)
    return None, 0
def ways():
    g, mem = graphics(); s = comfy_on(); F = Path(os.environ.get("LOCALAPPDATA", "-")) / "Framely" / "engine"
    row = lambda ok, n, t: print(f"{'READY' if ok else 'not yet':<9}{n:<13}{t}")
    row(s, "comfy", f"ComfyUI answers at {a.comfy}. Free, private." if s else f"free, on this computer. ComfyUI is not running at {a.comfy}." + (" Framely is installed here: its app makes clips too." if F.exists() else ""))
    print(f"{'':<22}graphics: {g or 'no NVIDIA card or Apple chip found'}{f', {mem} GB' if mem else ''}. " + ("Small open models should fit." if mem >= 8 else "Too weak for local video models: use a hosted model or the browser."))
    for n, k, t in (("openrouter", key("openrouter"), "about 35 models with one key (Veo, Seedance, Wan, Hailuo, Runway, Grok...). Paid per second."), ("gemini", gemini_keys(), "Google Veo. Paid per second."), ("fal", key("fal"), "every video model on fal.ai. Paid.")): row(k, n, t + ("" if k else f" Needs a key in ~/.video-studio-kit/keys/{n}.txt"))
    row(True, "browser", "free daily credits on Google Flow, Kling, Hailuo and others: the user logs in, you do the rest (workflow/reference/generators.md)")
def models():
    if a.via == "comfy":
        for m in catalog():
            if a.models.lower() in m["id"]: v = min(m["variants"], key=lambda x: x["min_vram_gb"]); print(f"{m['id']:<26}{'+'.join(m['modes']):<9}{'sound' if m['audio'] else '':<7}from {v['min_vram_gb']} GB graphics memory, {sum(f['size'] for f in v['files'])/1e9:.0f} GB download  [{m['license']}]")
        return
    for u, m in sorted(((or_price(m, a.seconds, a.resolution), m) for m in or_models()), key=lambda t: (t[0] is None, t[0] or 0)):
        if a.models.lower() in m["id"]: print(f"{m['id']:<38}{f'${u:.2f} for {a.seconds} s' if u is not None else 'price by tokens':<19}{'sound ' if m.get('generate_audio') else '      '}{'/'.join(m.get('supported_resolutions') or []):<24}{'first+last picture' if 'last_frame' in (m.get('supported_frame_images') or []) else 'first picture' if m.get('supported_frame_images') else ''}")
def files():
    (opts, _) = pick(); m, x = min(opts, key=lambda t: t[1]["min_vram_gb"]) if a.model else opts[0]
    print(f"{m['name']} ({x['id']}), licence: {m['license']}\nput into the ComfyUI folder under models/:")
    for f in x["files"]: print(f"  {f['dest']}  {f['size']/1e9:.1f} GB\n    {f['url']}")

if a.ways: ways()
elif a.models is not None: models()
elif a.files: files()
elif not a.prompt: p.error('give out.mp4 and "prompt", or --ways / --models')
else: {"comfy": comfy, "openrouter": openrouter, "gemini": gemini, "fal": fal}[a.via or ("comfy" if comfy_on() else "openrouter" if key("openrouter") else "gemini" if gemini_keys() else "fal" if key("fal") else sys.exit("no way to make AI video is ready, see --ways"))]()

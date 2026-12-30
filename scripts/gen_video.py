# One command for every AI video model: installed on this computer (ComfyUI) or hosted (OpenRouter, Gemini, fal). Only Python, nothing to install.
#   gen_video.py --ways                            what can make AI video on this computer right now
#   gen_video.py --models [word] [--seconds 5]     models to choose from, with the price of one clip
#   gen_video.py out.mp4 "prompt" [--via comfy|openrouter|gemini|fal] [--model ID] [--image first.jpg] [--last last.jpg]
#                [--seconds 5] [--aspect 9:16] [--resolution 720p] [--seed 1] [--no-audio] [--negative "..."] [--pay-ok 0.50]
#   gen_video.py out.mp4 --resume                  fetch a paid clip that was started but not saved (internet drop, closed window). Costs nothing extra.
#   comfy:  --workflow my.json (any ComfyUI "API format" file; {{PROMPT}} {{NEG_PROMPT}} {{WIDTH}} {{HEIGHT}} {{FRAMES}} {{FPS}} {{STEPS}} {{SEED}} {{IMAGE}} {{OUT_PREFIX}} are filled in)
#           --files (which model files a model needs and where they go)   --size 768x448   --comfy http://127.0.0.1:8188
#   fal:    --input '{"resolution":"1080p"}' (extra fields of that model)
# PAID ways never start by themselves: the price is shown first, and the clip is made only with --pay-ok <most dollars>, after the user said yes.
#   Price unknown (some models charge by tokens): it also needs --price-unknown-ok, after the user looked at the model's price page and said yes.
#   An option the model cannot do stops the script before any money is spent. It is never dropped in silence.
import argparse, base64, json, mimetypes, os, platform, random, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from http.client import HTTPException
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import key, gemini_paid
E = os.environ.get
OR, FAL, FALAPI, FALDOC, GEM = E("VS_OPENROUTER_URL", "https://openrouter.ai/api/v1"), E("VS_FAL_URL", "https://queue.fal.run"), E("VS_FALAPI_URL", "https://api.fal.ai/v1"), E("VS_FALDOC_URL", "https://fal.ai/api/openapi/queue/openapi.json"), E("VS_GEMINI_URL", "https://generativelanguage.googleapis.com/v1beta/")
WAIT = float(E("VS_WAIT", "10"))   # seconds between two looks at a running job
# Ready ComfyUI workflows for open models (Wan, LTX, HunyuanVideo, MiniMax), MIT, same author as this kit
CATALOG = "https://raw.githubusercontent.com/luzazzm-stack/framely/main/catalog/"

p = argparse.ArgumentParser(); p.add_argument("out", nargs="?"); p.add_argument("prompt", nargs="?")
for f in ("ways", "no-audio", "files", "resume", "price-unknown-ok"): p.add_argument("--" + f, action="store_true")
p.add_argument("--models", nargs="?", const=""); p.add_argument("--via", choices=["comfy", "openrouter", "gemini", "fal"])
for f in ("model", "image", "last", "workflow", "size", "input", "resolution", "negative"): p.add_argument("--" + f)
p.add_argument("--seconds", type=int); p.add_argument("--aspect"); p.add_argument("--seed", type=int); p.add_argument("--steps", type=int)
p.add_argument("--pay-ok", type=float, default=0.0); p.add_argument("--comfy", default=os.environ.get("COMFYUI_URL", "http://127.0.0.1:8188"))
a = p.parse_args()
GIVEN = {k for k, v in vars(a).items() if v not in (None, False)}   # what the user really asked for, before the defaults
a.seconds, a.aspect = a.seconds or 5, a.aspect or "9:16"

class Temporary(Exception): pass   # worth another try: no internet, busy server
def http(url, body=None, head=None, raw=False, timeout=120, soft=False):
    data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
    h = {"User-Agent": "video-studio-kit", **({"Content-Type": "application/json"} if isinstance(body, (dict, list)) else {}), **(head or {})}; host = urllib.parse.urlsplit(url).netloc
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, h), timeout=timeout) as r: b = r.read()
        return b if raw else json.loads(b)
    except urllib.error.HTTPError as e:
        t = f"error {e.code} from {host}: {e.read().decode(errors='replace')[:900]}"
        if soft and (e.code in (408, 425, 429) or e.code >= 500): raise Temporary(t)
        raise SystemExit(t)
    except (OSError, HTTPException, ValueError) as e:   # URLError and timeouts are OSErrors
        t = f"no good answer from {host}: {e}"
        if soft: raise Temporary(t)
        raise SystemExit(t)
def patient(url, head=None, raw=False, timeout=120):   # for a job that is already paid: keep trying for about 10 minutes
    n = 0
    while True:
        try: return http(url, None, head, raw, timeout, soft=True)
        except Temporary as e:
            n += 1; print(f"{e} (try {n}, the clip is not lost)", flush=True)
            if n >= 20: raise SystemExit(f"still no connection. The clip is paid for: fetch it later with  gen_video.py {a.out} --resume")
            time.sleep(min(WAIT * n, 60))

def data_url(f): return f"data:{mimetypes.guess_type(f)[0] or 'image/jpeg'};base64," + base64.b64encode(Path(f).read_bytes()).decode()
def save(b):
    if len(b) < 1000: raise SystemExit("error: the answer is not a video")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_bytes(b); print(f"ok {a.out} ({len(b)/1e6:.1f} MB)")
def pay(usd, what):
    print(f"{what}: price of this clip {f'about ${usd:.2f}' if usd is not None else 'UNKNOWN, look it up on the page of the model'}", flush=True)
    if usd is None and a.pay_ok > 0 and not a.price_unknown_ok:
        print("NOT STARTED: the limit in --pay-ok cannot be kept when the price is unknown. After the user saw the price page and said yes, add --price-unknown-ok"); sys.exit(3)
    if a.pay_ok <= 0 or (usd or 0) > a.pay_ok: print("NOT STARTED: ask the user, then run again with --pay-ok <most dollars>"); sys.exit(3)
def refuse(who, *names, tip=""):   # options the user gave that this model cannot do: stop before paying
    bad = [n for n in names if n in GIVEN]
    if bad: sys.exit(f"NOT STARTED: {who} cannot use " + ", ".join("--" + n.replace("_", "-") for n in bad) + (f". {tip}" if tip else ""))

# A paid job is written down next to the clip (out.mp4.job.json, no keys in it) until the clip is saved.
def slip(): return Path(a.out + ".job.json")
def start(url, body, head, job):
    if slip().exists(): sys.exit(f"NOT STARTED: a paid clip for {a.out} is still waiting. Fetch it with --resume, or delete {slip()} if you don't want it")
    slip().parent.mkdir(parents=True, exist_ok=True); slip().write_text("{}")   # first check that the note can be written, then spend
    try: j = http(url, body, head, soft=True)
    except SystemExit: slip().unlink(); raise   # refused: nothing was started
    except Temporary as e:
        slip().unlink(); sys.exit(f"{e}\nIt is not certain whether the clip was started. Look at the usage page of the service BEFORE running this again, or you may pay twice.")
    job = {"via": a.via_used, **job(j)}; slip().write_text(json.dumps(job, indent=1)); print(f"started {job['id']}", flush=True); return job
def ended(why): slip().unlink(missing_ok=True); sys.exit(f"error: {why}")
def finish(job):   # wait, download, save; the note goes away only when the clip is on the disk
    b = {"openrouter": or_wait, "gemini": gem_wait, "fal": fal_wait}[job["via"]](job); save(b); slip().unlink(missing_ok=True)
def resume():
    if not slip().exists(): sys.exit(f"nothing to fetch: there is no {slip()}")
    job = json.loads(slip().read_text()); job.get("id") or sys.exit(f"{slip()} is empty: the start was interrupted. Look at the usage page of the service"); finish(job)

# ---------- hosted: OpenRouter (one key, many models)
def or_models(): return http(OR + "/videos/models")["data"]
def or_price(m, sec, res=None, audio=True):  # dollars, or None when the model charges in another way (tokens)
    sk = m.get("pricing_skus") or {}; rows = []
    for k, v in sk.items():
        if re.search(r"input|reference|minimum|megapixel|continuation|hdr|token", k) or "second" not in k: continue
        n = float(v) / (100 if k.startswith("cents") else 1); tag = re.search(r"(\d+p|[124]k)$", k)
        fits = 2 if tag and tag.group(1) == (res or "720p").lower() else -3 if tag else 0
        rows.append((fits + (1 if ("without_audio" in k) == (not audio) else 0), fits, n))
    if not rows: return None
    top = max(r[0] for r in rows); same = [n for t, f, n in rows if t == top]
    usd = max(same if top >= 0 else [n for _, _, n in rows]) * sec   # two prices fit, or none does: show the higher one
    return max(usd, float(sk.get("minimum_cents_per_generation", 0)) / 100)

def openrouter():
    k = key("openrouter") or sys.exit("no OpenRouter key: put it in ~/.video-studio-kit/keys/openrouter.txt"); mid = a.model or "google/veo-3.1-lite"
    m = next((x for x in or_models() if x["id"] == mid), None) or sys.exit(f"{mid} is not in the list, see --models")
    refuse("OpenRouter", "input", "steps", "size", "workflow"); refuse("OpenRouter", "negative", tip="Write it into the prompt instead")
    fr = m.get("supported_frame_images") or []
    if "first_frame" not in fr: refuse(mid, "image")
    if "last_frame" not in fr: refuse(mid, "last", tip="--models shows which ones take a first and last picture")
    if not m.get("seed"): refuse(mid, "seed")
    d = [x for x in m.get("supported_durations") or [] if x > 0]; sec = a.seconds
    if d and sec not in d: sec = min(d, key=lambda x: abs(x - sec)); print(f"{mid} has no {a.seconds} s clips, using {sec} s")
    have = m.get("supported_resolutions") or []; res = next((r for r in have if a.resolution and r.lower() == a.resolution.lower()), None)
    if a.resolution and not res: refuse(mid, "resolution", tip=f"It has {', '.join(have) or 'no choice of size'}")
    res = res or next((r for r in ("1080p", "720p", "768p", "480p") if r in have), have[0] if have else None)
    if m.get("supported_aspect_ratios") and a.aspect not in m["supported_aspect_ratios"]: sys.exit(f"{mid} cannot do {a.aspect}, only {m['supported_aspect_ratios']}")
    pay(or_price(m, sec, res, not a.no_audio), f"{mid}, {sec} s, {res}")
    body = {"model": mid, "prompt": a.prompt, "duration": sec, "aspect_ratio": a.aspect, **({"resolution": res} if res else {})}
    if m.get("generate_audio"): body["generate_audio"] = not a.no_audio
    if a.seed is not None: body["seed"] = a.seed
    fi = [{"type": "image_url", "image_url": {"url": data_url(f)}, "frame_type": t} for f, t in ((a.image, "first_frame"), (a.last, "last_frame")) if f]
    if fi: body["frame_images"] = fi
    finish(start(OR + "/videos", body, {"Authorization": "Bearer " + k}, lambda j: {"id": j["id"]}))
def or_wait(job):
    h = {"Authorization": "Bearer " + (key("openrouter") or sys.exit("no OpenRouter key"))}
    while True:
        s = patient(f"{OR}/videos/{job['id']}", h)
        if s["status"] == "completed":
            if (s.get("usage") or {}).get("cost") is not None: print(f"really paid: ${s['usage']['cost']:.2f}")
            return patient(f"{OR}/videos/{job['id']}/content?index=0", h, raw=True, timeout=600)
        if s["status"] in ("failed", "cancelled", "expired"): ended(s.get("error") or s["status"])
        time.sleep(WAIT)

# ---------- hosted: Google video with a Gemini key (Gemini Omni Flash; Google shut Veo down there on 22 Oct 2026)
OMNI = {"360p": .0232, "720p": .0696, "1080p": .1043, "4k": .2086}   # dollars per second, price page of 30 Dec 2026
def gemini():
    k = gemini_paid() or sys.exit("no paid Gemini key: put it in ~/.video-studio-kit/keys/gemini.txt"); mid = a.model or "gemini-omni-1.2-flash"
    if mid.startswith("veo"): sys.exit("Google shut Veo down in the Gemini API on 22 Oct 2026. Use --model gemini-omni-1.2-flash, or Veo over OpenRouter: --via openrouter --model google/veo-3.1-lite")
    if not mid.startswith("gemini-omni"): sys.exit(f"{mid} does not make video, use gemini-omni-1.2-flash")
    refuse(mid, "input", "steps", "size", "workflow", "seed"); refuse(mid, "negative", tip="Write it into the prompt instead")
    refuse(mid, "no_audio", tip="It always makes sound: remove it afterwards with  ffmpeg -i clip.mp4 -an -c:v copy silent.mp4")
    if a.last and not a.image: sys.exit("--last needs --image too (first and last picture)")
    res = (a.resolution or "720p").lower(); most = 10 if a.last else 15
    if res not in OMNI: refuse(mid, "resolution", tip=f"It has {', '.join(OMNI)}")
    if a.aspect not in ("9:16", "16:9"): sys.exit(f"NOT STARTED: {mid} cannot do {a.aspect}, only 9:16 and 16:9")
    if not 3 <= a.seconds <= most: sys.exit(f"NOT STARTED: {mid} makes 3 to {most} s" + (" between two pictures" if a.last else ""))
    pay(OMNI[res] * a.seconds, f"{mid}, {a.seconds} s, {res}")
    pic = lambda f: {"type": "image", "data": base64.b64encode(Path(f).read_bytes()).decode(), "mime_type": mimetypes.guess_type(f)[0] or "image/jpeg"}
    body = {"model": mid, "background": True, "input": [*(pic(f) for f in (a.image, a.last) if f), {"type": "text", "text": a.prompt}],
            "response_format": {"type": "video", "aspect_ratio": a.aspect, "resolution": res, "duration": f"{a.seconds}s", "delivery": "uri"}}
    if a.image and not a.last: body["generation_config"] = {"video_config": {"task": "image_to_video"}}   # the picture is the first frame, not only an idea
    finish(start(GEM + "interactions", body, {"x-goog-api-key": k}, lambda j: {"id": j["id"]}))
def gem_wait(job):
    h = {"x-goog-api-key": gemini_paid() or sys.exit("no paid Gemini key")}
    while True:
        s = patient(f"{GEM}interactions/{job['id']}", h, timeout=600)
        if s["status"] == "completed":
            v = next((c for t in s.get("steps", []) if t.get("type") == "model_output" for c in t.get("content", []) if c.get("type") == "video"), None) or ended(f"no video in the answer: {str(s)[:400]}")
            if v.get("data"): return base64.b64decode(v["data"])
            f = GEM + "files/" + re.search(r"files/([\w-]+)", v["uri"]).group(1)
            while (st := patient(f, h).get("state")) != "ACTIVE":
                if st == "FAILED": ended("Google could not make the file")
                time.sleep(WAIT)
            return patient(f + ":download?alt=media", h, raw=True, timeout=600)
        if s["status"] in ("failed", "cancelled", "incomplete", "budget_exceeded"): ended(s.get("errors") or s["status"])
        time.sleep(WAIT)

# ---------- hosted: fal.ai (any video model there). Every model has its own option names, so they are read from its public form.
FAL_NAMES = {"image": ("image_url", "first_frame_url", "start_image_url"), "last": ("end_image_url", "last_frame_url", "tail_image_url", "last_image_url"), "seconds": ("duration", "duration_seconds", "num_seconds"),
             "aspect": ("aspect_ratio",), "resolution": ("resolution",), "seed": ("seed",), "no_audio": ("generate_audio", "enable_audio"), "negative": ("negative_prompt",), "steps": ("num_inference_steps",)}
def fal_form(model):
    c = http(f"{FALDOC}?{urllib.parse.urlencode({'endpoint_id': model})}").get("components", {}).get("schemas", {}); f = next((v for n, v in c.items() if n.endswith("Input")), None)
    f or sys.exit(f"NOT STARTED: fal has no form for {model}. Is the name right? (list: fal.ai/models)")
    def flat(v):   # follow links and "this or empty" to the real type and choices
        o = dict(v)
        for w in [*v.get("anyOf", []), *v.get("allOf", []), *([{"$ref": v["$ref"]}] if "$ref" in v else [])]:
            w = c.get(w["$ref"].split("/")[-1], {}) if "$ref" in w else w
            if w.get("type") != "null": o = {**w, **{x: y for x, y in o.items() if x not in ("anyOf", "allOf", "$ref")}}
        return o
    return {n: flat(v) for n, v in f["properties"].items()}, f.get("required", [])
def fal_body(form, required):
    body, own = {"prompt": a.prompt}, json.loads(a.input or "{}")
    for opt, names in FAL_NAMES.items():
        val = getattr(a, opt)
        if val in (None, False): continue
        f = next((n for n in names if n in form), None)
        if any(n in own for n in names): continue   # --input wins
        if not f:
            refuse(a.model, opt, tip=f"Its options: {', '.join(form)}. Use its own names with --input")
            print(f"note: {a.model} has no option for {opt}, it uses its own" + (" (from the picture)" if opt == "aspect" and a.image else "")); continue
        ch, v = form[f].get("enum"), data_url(val) if opt in ("image", "last") else False if opt == "no_audio" else val
        if ch and v not in ch:
            hit = next((x for x in ch if str(x).lower().rstrip("s") == str(v).lower()), None) if opt in ("seconds", "resolution") else None
            if hit is None:
                refuse(a.model, opt, tip=f"It has {ch}"); hit = min((x for x in ch if re.match(r"\d", str(x))), key=lambda x: abs(float(re.match(r"[\d.]+", str(x)).group()) - v)) if opt == "seconds" and any(re.match(r"\d", str(x)) for x in ch) else None
                if hit is None: print(f"note: {a.model} has no {opt} {v}, it uses its own default"); continue
                print(f"note: {a.model} has no {v} s clips, using {hit}")
            v = hit
        elif opt == "seconds" and form[f].get("type") == "string" and not ch: v = str(v)
        body[f] = v
    body.update(own); miss = [r for r in required if r not in body]
    if miss: sys.exit(f"NOT STARTED: {a.model} also needs {', '.join(miss)} (give a picture with --image / --last, or use --input)")
    return body
def fal():
    k = key("fal") or sys.exit("no fal key: put it in ~/.video-studio-kit/keys/fal.txt"); a.model or sys.exit("name the model, for example --model fal-ai/ltx-2.3/text-to-video (list: fal.ai/models)")
    refuse("fal", "size", "workflow", tip="Use --resolution, --aspect or --input"); body = fal_body(*fal_form(a.model)); h = {"Authorization": "Key " + k}; usd = None
    try:   # fal's own free price check for exactly this request
        r = http(FALAPI + "/models/pricing/estimate", {"items": [{"endpoint_id": a.model, "input": body}]}, h, soft=True)["items"][0]
        if r["status"] == "complete": usd = float(r.get("cost_total") or r["cost_subtotal"])
        else: print("fal cannot tell the price of this one:", (r.get("error") or {}).get("message") or [w.get("message") for w in r.get("warnings", [])])
    except (Temporary, SystemExit, KeyError, IndexError, TypeError, ValueError) as e: print("no price from fal:", str(e)[:200])
    show = {x: y for x, y in body.items() if not str(y).startswith("data:")}; print("sending:", json.dumps(show, ensure_ascii=False)[:600])
    pay(usd, a.model); finish(start(f"{FAL}/{a.model}", body, h, lambda j: {"id": j["request_id"], "status_url": j["status_url"], "response_url": j["response_url"]}))
def fal_wait(job):
    h = {"Authorization": "Key " + (key("fal") or sys.exit("no fal key"))}
    while True:
        s = patient(job["status_url"], h)
        if s["status"] == "COMPLETED":
            if s.get("error"): ended(s["error"])
            r = patient(job["response_url"], h); v = r.get("video") or (r.get("videos") or [None])[0] or ended(f"no video in the answer: {str(r)[:400]}")
            return patient(v["url"] if isinstance(v, dict) else v, raw=True, timeout=600)
        time.sleep(WAIT)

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
    refuse("a local model", "last", "no_audio", "resolution", "input", tip="Size: --size 768x448. Other settings: change them in your own workflow file (--workflow)")
    st = comfy_on() or sys.exit(f"ComfyUI does not answer at {a.comfy}. Start it (python main.py --listen 127.0.0.1 --port 8188), or name another address with --comfy")
    w, h, frames, fps, steps = 768, 448, None, 24, a.steps or 20
    if a.workflow:
        wf = Path(a.workflow).read_text(encoding="utf-8")
        for o, tag in (("image", "IMAGE"), ("seconds", "FRAMES"), ("size", "WIDTH"), ("aspect", "WIDTH"), ("steps", "STEPS"), ("seed", "SEED"), ("negative", "NEG_PROMPT")):
            if o in GIVEN and "{{" + tag + "}}" not in wf: sys.exit(f"--{o} has no effect: {a.workflow} has no {{{{{tag}}}}} in it")
    else:
        have = json.dumps(http(a.comfy + "/api/object_info", timeout=120)); opts, mode = pick(); ok = [(m, x) for m, x in opts if all(f["dest"].split("/", 1)[1] in have for f in x["files"])]
        if not ok: m, x = opts[0]; sys.exit(f"the files of {m['id']} are not in this ComfyUI. List them with: gen_video.py --files --model {m['id']}")
        m, x = ok[0]; D = x["defaults"]; w, h, fps, steps = D["width"], D["height"], D["fps"], a.steps or D["steps"]; print(f"model {m['id']} ({x['id']}), licence: {m['license']}", flush=True)
        wf = http(CATALOG + x["workflow"][mode], raw=True).decode()
    x, y = (float(v) for v in a.aspect.split(":")); area = w * h; w, h = (round((area * r) ** .5 / 32) * 32 for r in (x / y, y / x)) if abs(w / h * y / x - 1) > .15 else (w, h)   # same number of pixels, asked shape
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
    for n, k, t in (("openrouter", key("openrouter"), "about 35 models with one key (Veo, Seedance, Wan, Hailuo, Runway, Grok...). Paid per second."), ("gemini", gemini_paid(), "Google's own video model (Gemini Omni Flash). Paid per second."), ("fal", key("fal"), "every video model on fal.ai. Paid.")): row(k, n, t + ("" if k else f" Needs a key in ~/.video-studio-kit/keys/{n}.txt"))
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

def way():
    if a.via: return a.via
    if a.workflow or a.size: return "comfy"
    if a.model:   # the name of the model says which service it belongs to
        if a.model.startswith("fal-ai/"): return "fal"
        if a.model.startswith(("gemini-", "veo")): return "gemini"
        if "/" in a.model: return "openrouter" if any(m["id"] == a.model for m in or_models()) else "fal"
        return "comfy"
    return "comfy" if comfy_on() else "openrouter" if key("openrouter") else "gemini" if gemini_paid() else sys.exit("no way to make AI video is ready, see --ways" + (" (fal needs --model)" if key("fal") else ""))

if a.ways: ways()
elif a.models is not None: models()
elif a.files: files()
elif a.resume: a.out or p.error("give the out.mp4 of the clip to fetch"); resume()
elif not a.prompt: p.error('give out.mp4 and "prompt", or --ways / --models')
else:
    for f in (a.image, a.last, a.workflow):
        if f and not Path(f).is_file(): sys.exit(f"NOT STARTED: there is no file {f}")
    a.via_used = way(); {"comfy": comfy, "openrouter": openrouter, "gemini": gemini, "fal": fal}[a.via_used]()

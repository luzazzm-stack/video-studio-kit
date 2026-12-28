# Gemini watches the real videos (motion + sound) and critiques ours against the references.
# Usage: review.py ours.mp4 out.md ref1.mp4 [ref2.mp4 ...]   (prompt: env VS_REVIEW_PROMPT or review_prompt_template.txt — edit its story/brand lines per video)
# NOTE: this reviewer is a BUG FINDER, not a pass mark. It gave a pro Airbnb reference only 6/10; never chase a score.
import sys, os, json, base64, subprocess, tempfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import gemini_keys
KEYS = [k for _, k in gemini_keys()]
MODELS = ["gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3.5-flash"]
ours, out, refs = sys.argv[1], sys.argv[2], sys.argv[3:]
PROMPT_FILE = os.environ.get("VS_REVIEW_PROMPT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "review_prompt_template.txt"))
PROMPT = open(PROMPT_FILE, encoding="utf-8").read()
if "{{" in PROMPT: sys.exit("Copy review_prompt_template.txt into the project, fill in every {{...}}, then set VS_REVIEW_PROMPT to that copy.")
tmpd = tempfile.mkdtemp()
def make_proxy(src, name):   # 720p proxy keeps the request small
    p = os.path.join(tmpd, name)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "26", "-preset", "fast",
                    "-c:a", "aac", "-b:a", "128k", p], check=True)
    return p
proxy = make_proxy(ours, "ours.mp4")
def vid(p): return {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(open(p, "rb").read()).decode()}}
parts = [{"text": PROMPT}]
for i, r in enumerate(refs): parts += [{"text": f"REFERENCE VIDEO {os.path.basename(r)}:"}, vid(make_proxy(r, f"ref{i}.mp4"))]
parts += [{"text": "OUR AD (judge this one):"}, vid(proxy)]
body = {"contents": [{"parts": parts}], "generationConfig": {"temperature": 0.2}}
for m in MODELS:
    for key in KEYS:
        rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}", json.dumps(body).encode(), {"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(rq, timeout=600)); txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
            open(out, "w", encoding="utf-8").write(f"<!-- model {m} -->\n" + txt); print("ok", m); sys.exit(0)
        except Exception as e:
            print("fail", m, (e.read().decode()[:160] if hasattr(e, "read") else str(e)[:160]))
sys.exit(1)

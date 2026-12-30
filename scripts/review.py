# Gemini watches the real videos (motion + sound) and critiques ours against the references.
# Usage: review.py ours.mp4 out.md ref1.mp4 [ref2.mp4 ...] [--pay-ok 0.50]   (prompt: env VS_REVIEW_PROMPT or review_prompt_template.txt — edit its story/brand lines per video)
# Free key and Flash model by default; the stronger Pro model is paid and needs --pay-ok, after the user said yes.
# NOTE: this reviewer is a BUG FINDER, not a pass mark. It gave a pro Airbnb reference only 6/10; never chase a score.
import sys, os, base64, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gemini import take_pay_ok, watch, seconds
A, PAY = take_pay_ok(sys.argv[1:])
if len(A) < 2: sys.exit("usage: review.py ours.mp4 out.md [ref1.mp4 ...] [--pay-ok 0.50]")
ours, out, refs = A[0], A[1], A[2:]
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
m, txt = watch(parts, sum(map(seconds, [ours, *refs])), PAY)
open(out, "w", encoding="utf-8").write(f"<!-- model {m} -->\n" + txt); print("ok", m)

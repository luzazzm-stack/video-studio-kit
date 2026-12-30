# Shared Gemini calls for breakdown.py, review.py and gen_image.py. Import it, do not run it.
# The free key is used first and alone. The paid key is used only with --pay-ok <most dollars>, after the user said yes.
import json, os, subprocess, sys, urllib.error, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import gemini_free, gemini_paid
BASE = os.environ.get("VS_GEMINI_URL", "https://generativelanguage.googleapis.com/v1beta/")
FREE_MODELS = ["gemini-3.8-flash", "gemini-3.6-flash"]   # these have a free tier (price page, 30 Dec 2026)
PAID_MODEL, PRICE_IN, PRICE_OUT, MAX_OUT = "gemini-3.1-pro-preview", 2.0, 12.0, 32000   # dollars per million tokens; MAX_OUT caps the bill

def take_pay_ok(argv):
    """Takes --pay-ok N out of the arguments. Returns (the other arguments, N or 0)."""
    argv = list(argv)
    if "--pay-ok" not in argv: return argv, 0.0
    i = argv.index("--pay-ok")
    try: n = float(argv[i + 1])
    except (IndexError, ValueError): sys.exit("--pay-ok needs the most dollars, for example --pay-ok 0.50")
    del argv[i:i + 2]; return argv, n

def post(path, body, key, timeout=600):
    rq = urllib.request.Request(BASE + path, json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    return json.load(urllib.request.urlopen(rq, timeout=timeout))
def why(e): return f"{e.code} {e.read().decode(errors='replace')[:200]}" if isinstance(e, urllib.error.HTTPError) else str(e)[:200]

def seconds(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
    return float(r or 0)

def watch(parts, video_seconds, pay_ok, **gen):
    """Sends text + videos, returns (model, text). Free first; the paid model only within --pay-ok."""
    body = {"contents": [{"parts": parts}], "generationConfig": {"temperature": 0.2, "maxOutputTokens": MAX_OUT, **gen}}
    def ask(m, k):
        r = post(f"models/{m}:generateContent", body, k); c = r["candidates"][0]
        if c.get("finishReason") == "MAX_TOKENS": print(f"warning: {m} was cut off at {MAX_OUT} tokens, the answer is not complete")
        return m, "".join(p.get("text", "") for p in c["content"]["parts"])
    tok = video_seconds * 330 + 5000; big = tok > 200_000   # about 300 tokens per second of video; long inputs have a higher price
    most = tok / 1e6 * PRICE_IN * (2 if big else 1) + MAX_OUT / 1e6 * PRICE_OUT * (1.5 if big else 1)
    if pay_ok > 0:
        if most > pay_ok: print(f"NOT STARTED: {PAID_MODEL} can cost up to ${most:.2f}, more than --pay-ok {pay_ok:.2f}"); sys.exit(3)
        k = gemini_paid() or sys.exit("no paid Gemini key: put it in ~/.video-studio-kit/keys/gemini.txt")
        print(f"{PAID_MODEL}: up to ${most:.2f}", flush=True)
        try: return ask(PAID_MODEL, k)
        except Exception as e: sys.exit(f"fail {PAID_MODEL} (paid key) {why(e)}")   # no second paid try by itself
    k = gemini_free()
    if k:
        for m in FREE_MODELS:
            try: return ask(m, k)
            except Exception as e: print("fail", m, "(free key)", why(e))
    else: print("no free Gemini key (~/.video-studio-kit/keys/gemini2.txt)")
    print(f"NOT DONE for free. With the paid key ({PAID_MODEL}) this costs up to ${most:.2f}: ask the user, then run again with --pay-ok {most + .01:.2f}"); sys.exit(3)

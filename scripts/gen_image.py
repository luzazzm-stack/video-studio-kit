# Gemini picture (Nano Banana). PAID: Google has no free tier for pictures, so the price is shown first and nothing starts without --pay-ok.
# Usage: gen_image.py name "prompt" [aspect 1:1] [--model gemini-nano-banana-3] [--size 2K] [--pay-ok 0.10]  -> name.png
# For cut-out assets ask for "isolated on a perfectly plain flat pure white background", then run cutout.py name.
import argparse, base64, io, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gemini import post, why, gemini_paid
PRICE = {"gemini-nano-banana-3": {"1K": .034, "2K": .051, "4K": .113}, "gemini-3-pro-image": {"1K": .134, "2K": .134, "4K": .24}}   # dollars per picture, 30 Dec 2026
p = argparse.ArgumentParser(); p.add_argument("name"); p.add_argument("prompt"); p.add_argument("aspect", nargs="?", default="1:1")
p.add_argument("--model", default="gemini-nano-banana-3", choices=list(PRICE)); p.add_argument("--size", default="2K", choices=["1K", "2K", "4K"]); p.add_argument("--pay-ok", type=float, default=0.0)
a = p.parse_args(); usd = PRICE[a.model][a.size]
print(f"{a.model}, {a.size}: about ${usd:.2f} for one picture", flush=True)
if usd > a.pay_ok: print("NOT STARTED: ask the user, then run again with --pay-ok <most dollars>"); sys.exit(3)
k = gemini_paid() or sys.exit("no paid Gemini key: put it in ~/.video-studio-kit/keys/gemini.txt")
try:
    r = post("interactions", {"model": a.model, "input": [{"type": "text", "text": a.prompt}], "response_format": {"type": "image", "aspect_ratio": a.aspect, "image_size": a.size}}, k, 240)
except Exception as e: sys.exit(f"fail {a.model} {why(e)}")
pics = [c for s in r.get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "image" and c.get("data")]
if not pics: sys.exit(f"no picture in the answer: {str(r)[:300]}")
b = base64.b64decode(pics[-1]["data"]); out = a.name + ".png"; os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
if b[:4] != b"\x89PNG":   # the service may answer with a JPEG: keep the promise of a real PNG
    try:
        from PIL import Image; o = io.BytesIO(); Image.open(io.BytesIO(b)).save(o, "PNG"); b = o.getvalue()
    except ImportError: out = a.name + ".jpg"
open(out, "wb").write(b); print("ok", out, a.model)

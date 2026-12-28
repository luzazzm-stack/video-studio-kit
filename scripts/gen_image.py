# Gemini image generation (Nano Banana Pro first). Usage: gen_image.py name "prompt" [aspect]  -> name.png
# For cut-out assets ask for "isolated on a perfectly plain flat pure white background", then run cutout.py name.
import sys, json, base64, urllib.request
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import gemini_keys
KEYS = gemini_keys()
name, prompt = sys.argv[1], sys.argv[2]; ar = sys.argv[3] if len(sys.argv) > 3 else "1:1"
for model in ["gemini-3-pro-image-preview", "gemini-3.1-flash-image-preview"]:
    for tag, key in KEYS:
        body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": ar, "imageSize": "2K"}}}
        rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}", json.dumps(body).encode(), {"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(rq, timeout=240))
            for p in r["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    open(name + ".png", "wb").write(base64.b64decode(p["inlineData"]["data"])); print("ok", name, model, tag); sys.exit(0)
            print("no image", model, tag, str(r)[:200])
        except Exception as e:
            msg = e.read().decode()[:200] if hasattr(e, "read") else str(e)[:200]; print("fail", model, tag, msg)
sys.exit(1)

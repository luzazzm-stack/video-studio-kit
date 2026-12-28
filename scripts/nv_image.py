# NVIDIA FLUX image generation (free with an NVIDIA API key). Usage: nv_image.py out.jpg "prompt" [width height]
# Sizes must be multiples of 64 (e.g. 768x1344 for 9:16). Remove backgrounds afterwards with cutout.py if needed.
# flux.1-dev / schnell / kontext reached end of life on 2026-12-06 (HTTP 410); flux.2-klein-4b is the working model.
import sys, json, base64, random, urllib.request
sys.path.insert(0, __import__("os").path.dirname(__file__)); from keys import NVIDIA
out, prompt = sys.argv[1], sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 1024; h = int(sys.argv[4]) if len(sys.argv) > 4 else 1024
for model, steps in [("black-forest-labs/flux.2-klein-4b", 4), ("black-forest-labs/flux.1-dev", 28)]:
    rq = urllib.request.Request("https://ai.api.nvidia.com/v1/genai/" + model,
                                json.dumps({"prompt": prompt[:1800], "width": w, "height": h, "steps": steps}).encode(),
                                {"Authorization": "Bearer " + NVIDIA(), "Content-Type": "application/json", "Accept": "application/json"})
    try:
        art = json.load(urllib.request.urlopen(rq, timeout=420))["artifacts"][0]
    except Exception as e:
        print("fail", model, getattr(e, "code", ""), (e.read().decode()[:200] if hasattr(e, "read") else str(e)[:200])); continue
    if art.get("finishReason") not in (None, "SUCCESS"): print(f"blocked: {art.get('finishReason')}", model); continue
    open(out, "wb").write(base64.b64decode(art["base64"])); print("ok", out, model); sys.exit(0)
sys.exit(1)

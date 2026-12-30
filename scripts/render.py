# Renders an HTML timeline to MP4 with ADAPTIVE motion blur: the page's window.mbN(t) says how many sub-frames to average
# for the frame at t (1 = crisp; 16 = smooth blur for fast moves). 180-degree shutter.
# Usage: uv run -q --with playwright --with pillow --with numpy python render.py page.html DUR out.mp4 [--size 1920x1080]
#        (stills: add a 4th arg "t1,t2,..." -> st_<t>.jpg; slow on a weak computer)
# Size: --size, else the fixed size of the page body (its stage), else 1080x1920. The file says which colours it uses (bt709), so every player shows the same colours.
# It launches the SYSTEM Google Chrome (channel="chrome"), so `playwright install chromium` is NOT needed - only Chrome + ffmpeg on PATH (or env FFMPEG).
import asyncio, subprocess, sys, http.server, threading, functools, os, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
A = sys.argv[1:]; SIZE = None
if "--size" in A: i = A.index("--size"); SIZE = tuple(int(v) for v in A[i + 1].lower().split("x")); del A[i:i + 2]
PAGE, DUR, OUT = A[0], float(A[1]), A[2]
STILLS = [float(x) for x in A[3].split(",")] if len(A) > 3 else None
HERE = os.path.dirname(os.path.abspath(PAGE))   # serve the page's own folder (assets are relative to it)
PAGE = os.path.basename(PAGE)
FF = os.environ.get("FFMPEG", "ffmpeg")
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=HERE); h.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
FPS = 30; SHUTTER = .5 / FPS
T0 = float(os.environ.get("T0", "0"))   # start time for partial test renders (e.g. T0=6.5 with DUR=6)
async def shot(pg, **k):   # Chrome sometimes says "Unable to capture screenshot" once: a long render must not die from that
    for n in range(6):
        try: return await pg.screenshot(**k)
        except Exception as e:
            if n == 5: raise
            print("screenshot again:", str(e).splitlines()[0][:100], flush=True); await asyncio.sleep(.3 * (n + 1))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        URL = f"http://127.0.0.1:{srv.server_address[1]}/{PAGE}"; W, H = SIZE or (1080, 1920)
        if not SIZE:   # a page with a fixed stage keeps its size in any window
            got = []
            for vw, vh in ((1080, 1920), (1300, 700)):
                await pg.set_viewport_size({"width": vw, "height": vh}); await pg.goto(URL); got.append(await pg.evaluate("(() => { const r = document.body.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })()"))
            if got[0] == got[1] and min(got[0]) >= 200: W, H = got[0]
        W, H = W // 2 * 2, H // 2 * 2; print(f"size {W}x{H}", flush=True); await pg.set_viewport_size({"width": W, "height": H})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.evaluate("window.ready")
        if STILLS:   # storyboard / check frames, rendered in time order
            for t in sorted(STILLS):
                await pg.evaluate(f"renderFrame({t})"); await shot(pg, path=os.path.join(HERE, f"st_{t:05.2f}.jpg"), type="jpeg", quality=88)
            print("stills", len(STILLS), "errors", errs); await b.close(); return
        if os.environ.get("ALPHA"):   # transparent PNG frames (no blur) into this folder, e.g. for an overlay layer in an editor
            d = os.environ["ALPHA"]; os.makedirs(d, exist_ok=True)
            for i in range(round(DUR * FPS)):
                await pg.evaluate(f"renderFrame({T0 + i / FPS})"); await shot(pg, path=os.path.join(d, f"{i + 1:04d}.png"), omit_background=True)
            print("alpha frames", round(DUR * FPS), "errors", errs); await b.close(); return
        ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                               "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv",   # new ffmpeg ignores -color_primaries here
                               "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-threads", "6", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
        total = 0
        for i in range(round(DUR * FPS)):
            t0 = T0 + i / FPS; N =int(await pg.evaluate(f"window.mbN ? window.mbN({t0}) : 1")); total += N; acc = None
            for k in range(N):
                t = t0 + ((k - (N - 1) / 2) / N * SHUTTER if N > 1 else 0)
                await pg.evaluate(f"renderFrame({max(0, t)})")
                a = np.asarray(Image.open(io.BytesIO(await shot(pg, type="png"))).convert("RGB"), np.float32)
                acc = a if acc is None else acc + a
            ff.stdin.write((acc / N + .5).clip(0, 255).astype(np.uint8).tobytes())
            if i % 60 == 0: print("frame", i, "subframes so far", total, flush=True)
        ff.stdin.close(); code = ff.wait(); print("errors", errs, "subframes", total); await b.close()
        if code: sys.exit(f"ffmpeg failed with code {code}")
asyncio.run(main())

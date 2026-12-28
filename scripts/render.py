# Renders an HTML timeline to MP4 with ADAPTIVE motion blur: the page's window.mbN(t) says how many sub-frames to average
# for the frame at t (1 = crisp; 16 = smooth blur for fast moves). 180-degree shutter.
# Usage: uv run -q --with playwright --with pillow --with numpy python render.py page.html DUR out.mp4
#        (stills: add a 4th arg "t1,t2,..." -> st_<t>.jpg; slow on a weak computer)
# It launches the SYSTEM Google Chrome (channel="chrome"), so `playwright install chromium` is NOT needed - only Chrome + ffmpeg on PATH (or env FFMPEG).
import asyncio, subprocess, sys, http.server, threading, functools, os, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
PAGE, DUR, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
STILLS = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
HERE = os.path.dirname(os.path.abspath(PAGE))   # serve the page's own folder (assets are relative to it)
PAGE = os.path.basename(PAGE)
FF = os.environ.get("FFMPEG", "ffmpeg")
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=HERE); h.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
FPS = 30; SHUTTER = .5 / FPS
T0 = float(os.environ.get("T0", "0"))   # start time for partial test renders (e.g. T0=6.5 with DUR=6)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/{PAGE}"); await pg.evaluate("window.ready")
        if STILLS:   # storyboard / check frames, rendered in time order
            for t in sorted(STILLS):
                await pg.evaluate(f"renderFrame({t})"); await pg.screenshot(path=os.path.join(HERE, f"st_{t:05.2f}.jpg"), type="jpeg", quality=88)
            print("stills", len(STILLS), "errors", errs); await b.close(); return
        if os.environ.get("ALPHA"):   # transparent PNG frames (no blur) into this folder, e.g. for an overlay layer in an editor
            d = os.environ["ALPHA"]; os.makedirs(d, exist_ok=True)
            for i in range(round(DUR * FPS)):
                await pg.evaluate(f"renderFrame({T0 + i / FPS})"); await pg.screenshot(path=os.path.join(d, f"{i + 1:04d}.png"), omit_background=True)
            print("alpha frames", round(DUR * FPS), "errors", errs); await b.close(); return
        ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-framerate", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-threads", "6", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
        total = 0
        for i in range(round(DUR * FPS)):
            t0 = T0 + i / FPS; N =int(await pg.evaluate(f"window.mbN ? window.mbN({t0}) : 1")); total += N; acc = None
            for k in range(N):
                t = t0 + ((k - (N - 1) / 2) / N * SHUTTER if N > 1 else 0)
                await pg.evaluate(f"renderFrame({max(0, t)})")
                a = np.asarray(Image.open(io.BytesIO(await pg.screenshot(type="png"))).convert("RGB"), np.float32)
                acc = a if acc is None else acc + a
            ff.stdin.write((acc / N + .5).clip(0, 255).astype(np.uint8).tobytes())
            if i % 60 == 0: print("frame", i, "subframes so far", total, flush=True)
        ff.stdin.close(); ff.wait(); print("errors", errs, "subframes", total); await b.close()
asyncio.run(main())

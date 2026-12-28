# Storyboard sheets for the user: stills grid, and stills side by side with the reference video at the same beats.
# Usage:
#   python sheet.py stills STILLS_DIR OUT.jpg [--cols 7]                  # grid of frame-*.png from `hyperframes snapshot -o STILLS_DIR`
#   python sheet.py compare STILLS_DIR REF_VIDEO OUT.jpg --times 1.4,6.2  # top row = reference frames at --times, bottom = our stills
#   python sheet.py video VIDEO OUT.jpg [--fps 1]                         # frame sheet of a finished render (QA / reference study)
# Then OPEN the sheet on the user's screen (Windows: start "" OUT.jpg; macOS: open OUT.jpg) and ask for an OK.
import sys, os, glob, re, subprocess, argparse
ap = argparse.ArgumentParser(); ap.add_argument("mode"); ap.add_argument("args", nargs="+"); ap.add_argument("--cols", type=int, default=7)
ap.add_argument("--times", default=""); ap.add_argument("--fps", default="1"); a = ap.parse_args()
def ff(*x): subprocess.run(["ffmpeg", "-v", "error", "-y", *x], check=True)
def frames(d): return sorted(glob.glob(os.path.join(d, "frame-*.png")), key=lambda f: float(re.search(r"at-([\d.]+)s", f).group(1)))
if a.mode == "video":
    v, out = a.args; ff("-i", v, "-vf", f"fps={a.fps},scale=150:-2,tile=16x2", "-frames:v", "1", out)
elif a.mode == "stills":
    d, out = a.args; fs = frames(d); n = len(fs); c = a.cols; rows = (n + c - 1) // c
    inp = sum((["-i", f] for f in fs), []); fc = "".join(f"[{i}]scale=300:533[m{i}];" for i in range(n))
    for r in range(rows):
        idx = list(range(r * c, min(n, r * c + c)))
        fc += "".join(f"[m{i}]" for i in idx) + (f"hstack={len(idx)}" if len(idx) > 1 else "null") + (f",pad={300*c}:533:0:0:white" if len(idx) < c else "") + f"[r{r}];"
    fc += "".join(f"[r{r}]" for r in range(rows)) + (f"vstack={rows}" if rows > 1 else "null")
    ff(*inp, "-filter_complex", fc, out)
elif a.mode == "compare":
    d, ref, out = a.args; fs = frames(d); ts = [float(t) for t in a.times.split(",") if t.strip()]; n = min(len(fs), len(ts)); tmp = []
    if n == 0: print("no frames or --times given: nothing to compare, sheet skipped"); sys.exit(0)
    for i, t in enumerate(ts[:n]):
        p = os.path.join(d, f"_ref_{i}.png"); ff("-ss", str(t), "-i", ref, "-frames:v", "1", p); tmp.append(p)
    inp = sum((["-i", f] for f in tmp + fs[:n]), [])
    fc = "".join(f"[{i}]scale=270:480[x{i}];" for i in range(2 * n))
    hs = lambda k0: "".join(f"[x{k0+i}]" for i in range(n)) + (f"hstack={n}" if n > 1 else "null")   # 1 input: hstack needs >= 2, use null
    fc += hs(0) + "[top];" + hs(n) + "[bot];[top][bot]vstack"
    ff(*inp, "-filter_complex", fc, out)
print("wrote", a.args[-1])

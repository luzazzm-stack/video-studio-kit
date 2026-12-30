# Storyboard sheets for the user: stills grid, and stills side by side with the reference video at the same beats. Any shape of video; nothing is squashed.
# Usage:
#   python sheet.py stills STILLS_DIR OUT.jpg [--cols 7]                  # grid of frame-*.png from `hyperframes snapshot -o STILLS_DIR`
#   python sheet.py compare STILLS_DIR REF_VIDEO OUT.jpg --times 1.4,6.2  # top row = reference frames at --times, bottom = our stills
#   python sheet.py video VIDEO OUT.jpg [--fps 1]                         # frame sheets of the WHOLE video (QA / reference study); a long one gives OUT.jpg, OUT_2.jpg, ...
# Then OPEN the sheet on the user's screen (Windows: start "" OUT.jpg; macOS: open OUT.jpg) and ask for an OK.
import sys, os, glob, math, re, subprocess, argparse
ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["stills", "compare", "video"]); ap.add_argument("args", nargs="+"); ap.add_argument("--cols", type=int)
ap.add_argument("--times", default=""); ap.add_argument("--fps", default="1"); a = ap.parse_args()
def ff(*x): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *x], check=True)
def probe(f, what): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", what, "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split()[0].strip(",")
def shape(f): w, h = (int(v) for v in probe(f, "stream=width,height").split(",")[:2]); return w, h
def frames(d): return sorted(glob.glob(os.path.join(d, "frame-*.png")), key=lambda f: float(re.search(r"at-([\d.]+)s", f).group(1)))
def cell(f, wide, tall):   # one cell: the shape of the picture, wide pixels across for a landscape one, tall for a portrait one
    w, h = shape(f); cw = wide if w > h else tall; return cw // 2 * 2, round(cw * h / w / 2) * 2
def fit(cw, ch): return f"scale={cw}:{ch}:force_original_aspect_ratio=decrease,pad={cw}:{ch}:(ow-iw)/2:(oh-ih)/2:white,setsar=1"
made = []
if a.mode == "video":
    v, out = a.args; w, h = shape(v); fps = float(a.fps); c = a.cols or (16 if w <= h else 8)
    n = max(1, math.ceil(float(probe(v, "format=duration")) * fps)); rows = min(6, math.ceil(n / c)); base, ext = os.path.splitext(out)
    for old in glob.glob(glob.escape(base) + "_[0-9]*" + ext):   # sheets of an earlier, longer version
        if re.fullmatch(r"_\d+", old[len(base):len(old) - len(ext)]): os.remove(old)
    ff("-i", v, "-vf", f"fps={a.fps},scale={150 if w <= h else 300}:-2,tile={c}x{rows}", "-fps_mode", "passthrough", base.replace("%", "%%") + "_%d" + ext)
    os.replace(f"{base}_1{ext}", out); made = [out] + sorted((f for f in glob.glob(glob.escape(base) + "_[0-9]*" + ext) if re.fullmatch(r"_\d+", f[len(base):len(f) - len(ext)])), key=lambda f: int(re.search(r"_(\d+)\.\w+$", f).group(1)))
    print(f"{n} pictures, one row = {c / fps:g} s, one sheet = {c * rows / fps:g} s")
elif a.mode == "stills":
    d, out = a.args; fs = frames(d); n = len(fs)
    if not n: sys.exit(f"no frame-*.png in {d}")
    cw, ch = cell(fs[0], 480, 300); c = a.cols or (4 if cw > ch else 7); rows = (n + c - 1) // c
    inp = sum((["-i", f] for f in fs), []); fc = "".join(f"[{i}]{fit(cw, ch)}[m{i}];" for i in range(n))
    for r in range(rows):
        idx = list(range(r * c, min(n, r * c + c)))
        fc += "".join(f"[m{i}]" for i in idx) + (f"hstack={len(idx)}" if len(idx) > 1 else "null") + (f",pad={cw*c}:{ch}:0:0:white" if len(idx) < c and rows > 1 else "") + f"[r{r}];"
    fc += "".join(f"[r{r}]" for r in range(rows)) + (f"vstack={rows}" if rows > 1 else "null")
    ff(*inp, "-filter_complex", fc, out); made = [out]
elif a.mode == "compare":
    d, ref, out = a.args; fs = frames(d); ts = [float(t) for t in a.times.split(",") if t.strip()]; n = min(len(fs), len(ts)); tmp = []
    if n == 0: print("no frames or --times given: nothing to compare, sheet skipped"); sys.exit(0)
    if len(fs) != len(ts): print(f"WARNING: {len(fs)} stills but {len(ts)} --times, only the first {n} are compared")
    for i, t in enumerate(ts[:n]):
        p = os.path.join(d, f"_ref_{i}.png"); ff("-ss", str(t), "-i", ref, "-frames:v", "1", p); tmp.append(p)
    inp = sum((["-i", f] for f in tmp + fs[:n]), []); cw, ch = cell(fs[0], 480, 270)
    fc = "".join(f"[{i}]{fit(cw, ch)}[x{i}];" for i in range(2 * n))
    hs = lambda k0: "".join(f"[x{k0+i}]" for i in range(n)) + (f"hstack={n}" if n > 1 else "null")   # 1 input: hstack needs >= 2, use null
    fc += hs(0) + "[top];" + hs(n) + "[bot];[top][bot]vstack"
    ff(*inp, "-filter_complex", fc, out); made = [out]
print("wrote", " ".join(made))

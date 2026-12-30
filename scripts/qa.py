# Strict check of a finished video. It can say NO: exit code 1 when something fails.
# Usage: uv run -q --with numpy python qa.py final.mp4 [outdir]
#          [--size 1080x1920] [--dur 30]          what was ordered
#          [--script script.txt [--words w.json] [--language en]]   the spoken words of the finished file against the script (needs uv; w.json = a transcript you already have)
#          [--lufs -14]                           loudness target; a quiet film may be lower on purpose, for example --lufs -20
#          [--allow NAME="why"]                   accept one point on purpose, with the reason, for example --allow ending="loops back to frame 1"
# Four answers per point: PASS, FAIL (fix it, or --allow it with a reason), LOOK (a person must look or listen there), NOT MEASURED (never counts as good).
# It measures faults, not quality: a video that passes can still be boring. Read the sheet yourself, then use workflow/REVIEW.md.
import argparse, difflib, json, os, re, shutil, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 96, 96
p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("outdir", nargs="?"); p.add_argument("--size"); p.add_argument("--dur", type=float); p.add_argument("--script"); p.add_argument("--words")
p.add_argument("--language"); p.add_argument("--lufs", type=float, default=-14.0); p.add_argument("--allow", action="append", default=[]); a = p.parse_args()
v = a.video; os.path.isfile(v) or sys.exit(f"there is no file {v}"); out = a.outdir or os.path.dirname(os.path.abspath(v)); os.makedirs(out, exist_ok=True)
allow = {}
for x in a.allow:
    n, _, why = x.partition("="); why.strip() or p.error(f'--allow {n} needs a reason: --allow {n}="why"'); allow[n.strip()] = why.strip()
rows = []
def say(name, ok, text):   # ok: True, False, "look", None
    res = {True: "PASS", False: "FAIL", "look": "LOOK", None: "NOT MEASURED"}[ok]
    if res == "FAIL" and name in allow: res, text = "ALLOWED", f"{text} | reason: {allow[name]}"
    rows.append((res, name, text))
def ts(l, n=8): return ", ".join(f"{t:.2f}" for t in l[:n]) + (f" and {len(l) - n} more" if len(l) > n else "")
def spans(mask):   # [first, last] of every run of True
    d = np.diff(np.concatenate([[0], np.asarray(mask, int), [0]])); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1))
def run(*c, **k): return subprocess.run(c, capture_output=True, **k)

# ---------- the file
I = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v).stdout or b"{}")
vs = next((s for s in I.get("streams", []) if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None); au = next((s for s in I.get("streams", []) if s["codec_type"] == "audio"), None)
if not vs: sys.exit("FAIL: no picture in this file")
q = lambda s: (lambda n, d: n / d if d else 0)(*(float(x) for x in s.split("/")))
fps = q(vs.get("r_frame_rate", "30/1")) or 30; avg = q(vs.get("avg_frame_rate", "0/0")) or fps; w, h = vs["width"], vs["height"]; total = float(I["format"]["duration"]); vd, ad = float(vs.get("duration") or total), float((au or {}).get("duration") or total)
if fps > 120: fps = avg   # a file whose rate field is only a clock
if a.size: say("size", f"{w}x{h}" == a.size.lower(), f"{w}x{h}, ordered {a.size}")
else: say("size", min(w, h) >= 1080 or "look", f"{w}x{h}" + ("" if min(w, h) >= 1080 else ", smaller than 1080"))
if a.dur: say("length", abs(total - a.dur) <= .3, f"{total:.2f} s, ordered {a.dur:g} s")
say("frame rate", abs(fps - avg) / fps < .01 or "look", f"{avg:.2f} frames a second" + ("" if abs(fps - avg) / fps < .01 else f", not steady (the file says {fps:.2f})"))
tags = [vs.get(k, "unknown") for k in ("color_space", "color_primaries", "color_transfer")]; missing = [t for t in tags if t in ("unknown", "reserved", "unspecified")]
say("colour tags", not missing, "/".join(tags) + (". Players will guess the colours. H.264 made with the usual bt709 colours: ffmpeg -i in.mp4 -c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 out.mp4" if missing else ""))
say("plays everywhere", vs.get("pix_fmt") in ("yuv420p", "yuvj420p") and vs["codec_name"] in ("h264", "hevc") and vs.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{vs['codec_name']}, {vs.get('pix_fmt')}, pixel shape {vs.get('sample_aspect_ratio', '1:1')}")

# ---------- the picture: every frame, small and grey
P = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", v, "-map", f"0:{vs['index']}", "-vf", f"fps={fps:.5f},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
mean, std, d1, d2, most, up, down = [], [], [0.0], [0.0, 0.0], [0], [0.0], [0.0]; prev = prev2 = None
while len(b := P.stdout.read(W * H)) == W * H:
    f = np.frombuffer(b, np.uint8).astype(np.int16); mean.append(f.mean()); std.append(f.std())
    if prev is not None:
        d = f - prev; ad_ = np.abs(d); d1.append(ad_.mean()); most.append(int(ad_.max()))
        la, lb = (prev / 255.) ** 2.2, (f / 255.) ** 2.2; big = (np.abs(lb - la) >= .1) & (np.minimum(la, lb) < .8); up.append(float((big & (d > 0)).mean())); down.append(float((big & (d < 0)).mean()))
    if prev2 is not None: d2.append(np.abs(f - prev2).mean())
    prev2, prev = prev, f
P.wait(); n = len(mean); mean, std, d1, most = map(np.array, (mean, std, d1, most)); d2 = np.array(d2[:n]); T = lambda i: i / fps
if n < 3: say("picture", None, "fewer than 3 frames could be read")
else:
    flat = spans(std < 4); say("empty frames", not flat, "none" if not flat else "one flat colour at " + "; ".join(f"{T(x):.2f}-{T(y + 1):.2f} s" for x, y in flat[:8]))
    say("first frame", bool(mean[0] >= 12 and std[0] >= 4), f"brightness {mean[0]:.0f} of 255" + ("" if mean[0] >= 12 and std[0] >= 4 else ": the first picture is black or empty"))
    dark = next((n - x for x, y in spans(mean < 10) if y == n - 1), 0); still = next((n - x for x, y in spans(most <= 3) if y == n - 1), 0)
    say("ending", dark / fps <= .5 and still / fps <= 3, f"black for {dark / fps:.1f} s, still for {still / fps:.1f} s at the end")
    odd = np.array([0 < i < n - 1 and d1[i] > 6 and d1[i + 1] > 6 and d2[i + 1] < .3 * min(d1[i], d1[i + 1]) for i in range(n)]); wild = lambda x, y: np.median(np.concatenate([d1[max(1, x - 6):max(1, x - 1)], d1[y + 3:y + 8], [0]])) > 3   # everything around it moves hard too: ringing, shaking, a fight
    one = [T(x) for x, y in spans(odd) if y - x < 2 and not wild(x, y)]; shake = [T(x) for x, y in spans(odd) if y - x >= 2 or wild(x, y)]
    say("one-frame pops", False if one else "look" if shake else True, "none" if not one and not shake else (f"a single wrong frame at {ts(one)} s. " if one else "") + (f"the picture jumps back and forth at {ts(shake)} s: a wanted shake?" if shake else ""))
    fr = [(x, y) for x, y in spans(most <= 3) if (y - x + 1) / fps >= 1 and y != n - 1]; lng = [s for s in fr if (s[1] - s[0] + 1) / fps >= 4]
    say("frozen picture", False if lng else "look" if fr else True, "never still for 1 s or more" if not fr else "nothing at all moves at " + "; ".join(f"{T(x):.1f}-{T(y + 1):.1f} s" for x, y in fr[:8]) + ". A held card or face can be right: is it on purpose?")
    turn, last = [], 0   # big light/dark changes over a quarter of the picture that go up, down, up...
    for i in range(1, n):
        s = 1 if up[i] >= .25 and up[i] > down[i] else -1 if down[i] >= .25 else 0
        if s and s != last: turn.append(T(i)); last = s
    worst = max(((sum(1 for u in turn if t <= u < t + 1)), t) for t in turn) if turn else (0, 0)
    say("flashes", worst[0] <= 6, f"at most {worst[0] // 2} in one second" + (f", at {worst[1]:.1f} s: more than 3 can hurt people with epilepsy" if worst[0] > 6 else "") + " (simple measurement)")

# ---------- the sound
if not au: say("sound", "look", "this file has no sound: is that on purpose?")
else:
    say("sound and picture end together", abs(vd - ad) <= .15, f"picture {vd:.2f} s, sound {ad:.2f} s")
    e = run("ffmpeg", "-nostdin", "-hide_banner", "-i", v, "-map", f"0:{au['index']}", "-af", "ebur128=peak=true", "-f", "null", "-", text=True, errors="replace").stderr
    try: L = float(e.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); TP = float(e.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
    except (IndexError, ValueError): L = TP = None
    if L is None or L < -60: say("loudness", False, "the sound is silent")
    else: say("loudness", abs(L - a.lufs) <= 1.5, f"{L:.1f} LUFS, target {a.lufs:g}"); say("peak", TP <= -1, f"{TP:.1f} dBTP, must be -1 or lower (mix to -1.5: making the mp4 adds a little)")
    SR = 48000; x = np.frombuffer(run("ffmpeg", "-nostdin", "-v", "error", "-i", v, "-map", f"0:{au['index']}", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-").stdout, np.float32)
    if len(x) > SR:
        k = SR // 100; r = np.sqrt((x[:len(x) // k * k].reshape(-1, k) ** 2).mean(1) + 1e-12); db = 20 * np.log10(r); loud = np.percentile(db, 90)
        tail = db[-4:-1].max(); fades = bool(tail < max(loud - 12, -45)); say("sound ends cleanly", fades, f"the last moment is at {tail:.0f} dB" + ("" if fades else ": the sound is cut off, it needs a fade"))
        j = np.abs(np.diff(x, 2, prepend=[0, 0])); m = len(j) // k * k; jm = j[:m].reshape(-1, k); top = jm.max(1); rest = np.partition(jm, -12, axis=1)[:, -12] + 1e-4   # a click: one jump far above everything around it
        ck = [i / 100 for i in range(len(top)) if top[i] > .12 and top[i] > 8 * rest[i]]; say("clicks", "look" if ck else True, "none found" if not ck else f"sudden jumps at {ts(ck)} s: listen there")
        gap = [(u, z) for u, z in spans(db < -70) if z - u >= 20 and u > 5 and z < len(db) - 6 and db[u - 2] > loud - 25]; say("holes in the sound", "look" if gap else True, "none" if not gap else "total silence at " + "; ".join(f"{u / 100:.2f}-{(z + 1) / 100:.2f} s" for u, z in gap[:8]) + ": is it on purpose?")
    else: say("clicks and ending of the sound", None, "less than 1 s of sound")

# ---------- the words
def norm(t): return re.findall(r"[^\W_]+", re.sub(r"['’]", "", t.lower()))
if not a.script: say("words", None, "give --script script.txt when somebody speaks")
elif not au: say("words", False, "there is a script but no sound")
else:
    wf = a.words
    if not wf and shutil.which("uv"):
        d = tempfile.mkdtemp(); r = run("uv", "run", "-q", "--python", "3.12", "--with", "faster-whisper", "python", os.path.join(HERE, "transcribe_local.py"), os.path.abspath(v), "--edit-dir", d, *(["--language", a.language] if a.language else []))
        fs = [os.path.join(b, f) for b, _, l in os.walk(d) for f in l if f.endswith(".json")]; wf = fs[0] if fs else None
    if not wf: say("words", None, "no transcript could be made: give one with --words")
    else:
        J = json.load(open(wf, encoding="utf-8")); heard = norm(J.get("text") or " ".join(z["text"] for z in J.get("words", []))); want = norm(open(a.script, encoding="utf-8").read())
        M = difflib.SequenceMatcher(None, want, heard, autojunk=False); hit = sum(b.size for b in M.get_matching_blocks()); part = hit / max(1, len(want))
        lost = [" ".join(want[i1:i2]) for t, i1, i2, _, _ in M.get_opcodes() if t in ("replace", "delete")]
        say("words", False if part < .8 else True if not lost else "look", f"{part:.0%} of the script is heard" + (". Not heard as written: " + " | ".join(lost[:8]) if lost else ""))

for u in set(allow) - {r[1] for r in rows}: print(f'note: --allow {u} fits no point (names: {", ".join(r[1] for r in rows)})')
wd = max(len(r[1]) for r in rows)
for r in rows: print(f"{r[0]:<13}{r[1]:<{wd + 2}}{r[2]}")
sheet = os.path.join(out, os.path.splitext(os.path.basename(v))[0] + "_sheet.jpg"); print("\nsheet:", run(sys.executable, os.path.join(HERE, "sheet.py"), "video", v, sheet, "--fps", "2", text=True).stdout.strip().replace("\n", " | "))
c = {k: sum(r[0] == k for r in rows) for k in ("FAIL", "LOOK", "NOT MEASURED", "ALLOWED")}
print(f"\n{'NO: ' + str(c['FAIL']) + ' to fix' if c['FAIL'] else 'No fault measured'}, {c['LOOK']} to look at, {c['NOT MEASURED']} not measured, {c['ALLOWED']} allowed on purpose. Now look at the sheet and do workflow/REVIEW.md."); sys.exit(1 if c["FAIL"] else 0)

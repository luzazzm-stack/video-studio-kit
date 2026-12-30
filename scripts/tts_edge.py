# Voice-over with edge-tts (Microsoft neural voices, free, needs internet). One line per sentence group.
# Usage: uv run -q --with soundfile --with numpy python tts_edge.py lines.txt OUTDIR [--voice en-GB-RyanNeural] [--rate +8%] [--gaps 0.25,0.3,...]
#   Slower: --rate=-10% (with the = sign).   lines.txt: one VO line per row (blank rows ignored). Writes OUTDIR/vo.wav (24 kHz mono, lines joined with gaps + 2 s tail)
#   and OUTDIR/vo_segments.json [{line,text,start,end}] which the composition + mix use as the beat sheet.
# Good male voices: en-GB-RyanNeural (UK, warm), en-US-AndrewNeural (US). Female: en-US-AvaNeural, en-GB-SoniaNeural.
# List all: edge-tts --list-voices. Spell out URLs the way they should be said ("example travel dot com").
import subprocess, json, os, sys, argparse, shutil, numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument("lines"); ap.add_argument("outdir")
ap.add_argument("--voice", default="en-GB-RyanNeural"); ap.add_argument("--rate", default="+0%"); ap.add_argument("--gaps", default="")
a = ap.parse_args()
L = [l.strip() for l in open(a.lines, encoding="utf-8") if l.strip()]
G = [float(x) for x in a.gaps.split(",")] if a.gaps else [0.25] + [0.4] * (len(L) - 1)
exe = shutil.which("edge-tts") or sys.exit("edge-tts not found: run setup/install (uv tool install edge-tts)")
os.makedirs(os.path.join(a.outdir, "vo_lines"), exist_ok=True)
SR, out, segs, t = 24000, [], [], 0.0
for i, s in enumerate(L):
    mp = os.path.join(a.outdir, "vo_lines", f"L{i+1}.mp3"); wv = mp[:-4] + ".wav"
    r = subprocess.run([exe, "-v", a.voice, f"--rate={a.rate}", f"--text={s}", "--write-media", mp], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit(f"edge-tts failed on line {i+1}: {(r.stderr or r.stdout).strip()[-400:]}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp, "-ar", str(SR), "-ac", "1", wv], check=True)
    x, _ = sf.read(wv, dtype="float32"); idx = np.where(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - int(.02 * SR)): idx[-1] + int(.08 * SR)]
    else: print(f"WARNING: line {i+1} is silent (no sample > 0.01); keeping it untrimmed", file=sys.stderr)
    g = G[i] if i < len(G) else 0.4
    out.append(np.zeros(int(g * SR), np.float32)); t += g
    segs.append({"line": i + 1, "text": s, "start": round(t, 3), "end": round(t + len(x) / SR, 3)})
    out.append(x); t += len(x) / SR
out.append(np.zeros(int(2.0 * SR), np.float32))
sf.write(os.path.join(a.outdir, "vo.wav"), np.concatenate(out), SR)
json.dump(segs, open(os.path.join(a.outdir, "vo_segments.json"), "w"), indent=1)
for s in segs: print(s["line"], s["start"], s["end"], s["text"])
print("total", round(t + 2.0, 2))

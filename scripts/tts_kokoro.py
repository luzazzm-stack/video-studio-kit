# Offline voice-over with Kokoro (local ONNX model, no internet after setup). Same inputs/outputs as tts_edge.py.
# Usage: uv run -q --with kokoro-onnx --with soundfile python tts_kokoro.py lines.txt OUTDIR [--voice af_heart] [--speed 1.1] [--lang en-us]
# Model files: ~/.cache/kokoro/kokoro-v1.0.onnx + voices-v1.0.bin (setup downloads them). List voices with --list.
# Female: af_heart (US), af_bella, bf_emma (UK). Male: am_michael, am_adam, bm_george, bm_fable.
import os, sys, json, argparse, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
K = os.path.join(os.path.expanduser("~"), ".cache", "kokoro")
k = Kokoro(os.path.join(K, "kokoro-v1.0.onnx"), os.path.join(K, "voices-v1.0.bin"))
ap = argparse.ArgumentParser(); ap.add_argument("lines", nargs="?"); ap.add_argument("outdir", nargs="?")
ap.add_argument("--voice", default="af_heart"); ap.add_argument("--speed", type=float, default=1.1)
ap.add_argument("--lang", default="en-us"); ap.add_argument("--gaps", default=""); ap.add_argument("--list", action="store_true")
a = ap.parse_args()
if a.list: print(k.get_voices()); sys.exit()
L = [l.strip() for l in open(a.lines, encoding="utf-8") if l.strip()]
G = [float(x) for x in a.gaps.split(",")] if a.gaps else [0.25] + [0.4] * (len(L) - 1)
os.makedirs(os.path.join(a.outdir, "vo_lines"), exist_ok=True)
out, segs, t, sr = [], [], 0.0, 24000
for i, s in enumerate(L):
    x, sr = k.create(s, voice=a.voice, speed=a.speed, lang=a.lang)
    idx = np.where(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - int(.02 * sr)): idx[-1] + int(.08 * sr)]
    else: print(f"WARNING: line {i+1} is silent (no sample > 0.01); keeping it untrimmed", file=sys.stderr)
    sf.write(os.path.join(a.outdir, "vo_lines", f"L{i+1}.wav"), x, sr)
    g = G[i] if i < len(G) else 0.4
    out.append(np.zeros(int(g * sr), np.float32)); t += g
    segs.append({"line": i + 1, "text": s, "start": round(t, 3), "end": round(t + len(x) / sr, 3)})
    out.append(x.astype(np.float32)); t += len(x) / sr
out.append(np.zeros(int(2.0 * sr), np.float32))
sf.write(os.path.join(a.outdir, "vo.wav"), np.concatenate(out), sr)
json.dump(segs, open(os.path.join(a.outdir, "vo_segments.json"), "w"), indent=1)
for s in segs: print(s["line"], s["start"], s["end"], s["text"])
print("total", round(t + 2.0, 2))

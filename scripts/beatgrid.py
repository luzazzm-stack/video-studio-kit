# Music analysis for beat-synced editing: tempo, beat times, strong hits, energy per 0.5 s, drops, best window.
# Usage: beatgrid.py track.(wav|mp3|m4a) out.json [--window 28] [--drop-at 3.9]
#   --window: length of the edit; picks the most energetic window (or one that puts the biggest drop at --drop-at s).
# Output JSON: tempo, beats (track time), grid (beats relative to the chosen window start), start, drops, energy.
import sys, json, subprocess, tempfile, os, numpy as np, librosa
src, out = sys.argv[1], sys.argv[2]
A = sys.argv[3:]; W = float(A[A.index("--window") + 1]) if "--window" in A else 30.0
DROP_AT = float(A[A.index("--drop-at") + 1]) if "--drop-at" in A else None
wav = src
if not src.lower().endswith(".wav"):
    wav = os.path.join(tempfile.mkdtemp(), "a.wav"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "22050", wav], check=True)
y, sr = librosa.load(wav, sr=22050, mono=True); dur = len(y) / sr
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
on = librosa.onset.onset_strength(y=y, sr=sr); ot = librosa.times_like(on, sr=sr)
rms = librosa.feature.rms(y=y)[0]; rt = librosa.times_like(rms, sr=sr)
parts = [rms[(rt >= x) & (rt < x + .5)] for x in np.arange(0, dur, .5)]; energy = [round(float(20 * np.log10(q.mean() + 1e-9)), 1) for q in parts if len(q)]   # the last piece can be empty
# drops = big energy rise after a quieter stretch, snapped to the nearest beat
drops = []
for i in range(4, len(energy) - 2):
    before, after = np.mean(energy[i - 4:i]), np.mean(energy[i:i + 2])
    if after - before > 5: drops.append(i * .5)
snap = lambda t: float(beats[np.argmin(np.abs(beats - t))]) if len(beats) else t
drops = sorted(set(round(snap(d), 3) for d in drops))
fit = [x for x in drops if x - DROP_AT >= 0 and x - DROP_AT + W <= dur] if DROP_AT is not None else []   # only drops that let the window fit the track
if fit:
    d = max(fit, key=lambda x: np.mean(energy[int(x * 2):int(x * 2) + 4]))
    start = d - DROP_AT
else:
    best, start = -1e9, 0.0
    for s in np.arange(0, max(0.01, dur - W), .5):
        e = np.mean(energy[int(s * 2):int((s + W) * 2)])
        if e > best: best, start = e, s
    start = snap(start)
grid = [round(float(b - start), 3) for b in beats if start - 2 <= b <= start + W + 1]
json.dump({"track": os.path.basename(src), "duration": round(dur, 2), "tempo": round(float(np.atleast_1d(tempo)[0]), 1), "beats": [round(float(b), 3) for b in beats],
           "start": round(float(start), 3), "window": W, "grid": grid, "drops": drops, "energy_per_0.5s": energy}, open(out, "w"), indent=1)
print(f"tempo {float(np.atleast_1d(tempo)[0]):.1f}  start {start:.2f}s  drops {drops[:6]}  grid beats {len(grid)}")

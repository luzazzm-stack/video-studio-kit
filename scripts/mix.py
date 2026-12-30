# Final soundtrack: music ducked under the voice-over + one clean SFX per on-screen action. -14 LUFS, peak -1.5 dBFS.
# Usage: uv run -q --with numpy --with soundfile --with scipy --with pyloudnorm python mix.py \
#          --music track.mp3 --start 7.57 --vo vo.wav --segments vo_segments.json --dur 30.6 [--cues cues.json] --out mix.wav
#   --start: where in the track to begin (from beatgrid.py "start"). --cues: JSON list of [time, sfx, gain, hit]
#   sfx = kit name (whoosh, impact, pop, tick, click, riser) or any file path. hit=true ducks the music for that hit.
# Example cues: [[0.96,"impact",0.26,true],[1.05,"pop",0.3,false],[9.25,"click",0.45,true]]
# Run it once per music candidate to make previews; the user picks the track.
import sys, os, json, argparse, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sfxmix import Mix, SR, _load, _wav
ap = argparse.ArgumentParser()
for k in ("music", "vo", "segments", "out"): ap.add_argument("--" + k, required=True)
ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--dur", type=float, required=True)
ap.add_argument("--cues", default=""); ap.add_argument("--music-gain", type=float, default=.55); ap.add_argument("--duck-db", type=float, default=-8)
a = ap.parse_args()
SFX = os.path.join(os.path.expanduser("~"), ".video-studio-kit", "skills", "sound-effects", "sfx", "kit")   # put there by setup/skills.py
def sound(n):
    f = n if os.path.exists(n) else os.path.join(SFX, n + ".ogg")
    if not os.path.exists(f): sys.exit(f"no sound '{n}': give a file path, or a kit name " + (", ".join(sorted(x[:-4] for x in os.listdir(SFX) if x.endswith(".ogg"))) if os.path.isdir(SFX) else "(the kit sounds are not installed: python KIT/setup/skills.py)"))
    return f
cues = [(t, n, sound(n), g, h) for t, n, g, h in (json.load(open(a.cues, encoding="utf-8")) if a.cues else [])]   # checked before the slow part
m = Mix(a.music, start=a.start, dur=a.dur, music_gain=a.music_gain)
env = np.ones(m.N); dk = 10 ** (a.duck_db / 20); r = int(.15 * SR)
for s in json.load(open(a.segments, encoding="utf-8")):
    s0, s1 = max(0, int((s["start"] - .08) * SR)), min(m.N, int((s["end"] + .1) * SR))
    if s0 >= m.N: continue
    env[s0:s1] = np.minimum(env[s0:s1], dk)
    env[max(0, s0 - r):s0] = np.minimum(env[max(0, s0 - r):s0], np.linspace(1, dk, s0 - max(0, s0 - r)))
    e2 = min(m.N, s1 + r); env[s1:e2] = np.minimum(env[s1:e2], np.linspace(dk, 1, e2 - s1))
fo = min(m.N, int(2.0 * SR)); env[m.N - fo:] *= np.linspace(1, 0, fo) ** 2
m.mus *= env[:, None]
m.put(_load(_wav(a.vo)), 0.0, gain=1.0)
for t, n, f, g, h in cues:
    if t < a.dur: m.put(f, t, gain=g, hit=h, peak_on=(n == "impact"))
m.render(a.out)

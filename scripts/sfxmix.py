# Sound-design mixer library. Import it from a per-video mix script:
#   from sfxmix import Mix
#   m = Mix("music.wav", start=52.99, dur=28.2)          # music slice (fade in/out added)
#   m.put("sfx/whoosh.wav", t=3.92, gain=.8, pan=0, hit=True, peak_on=True)   # peak_on: loudest point lands ON t
#   m.put(m.pop(900), t=5.1, gain=.6)                     # synth helpers: pop, tick, boink, soft
#   m.render("out.wav")                                  # ducks music under hits, normalises to -14 LUFS, limits to -1.5 dBFS
# Rules learned the hard way: real SFX files beat chopped reference audio (clicks); SFX must sit within ~3-6 dB of the music;
# never tanh-clip; check "clipped 0" in the printout.
import subprocess, numpy as np, soundfile as sf, scipy.signal as ss, tempfile, os
from scipy.ndimage import minimum_filter1d
SR = 44100
def _load(p):
    x, sr = sf.read(p, always_2d=True)
    if sr != SR: x = ss.resample_poly(x, SR, sr, axis=0)
    return x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, 1)
def _wav(p):
    if p.lower().endswith(".wav"): return p
    o = os.path.join(tempfile.mkdtemp(), "m.wav"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", p, "-ar", str(SR), "-ac", "2", o], check=True); return o
class Mix:
    def __init__(self, music, start=0.0, dur=None, music_gain=.55):
        m = _load(_wav(music)); m = m[int(start * SR):]; m = m[: int(dur * SR)] if dur else m
        if not len(m): raise SystemExit(f"the music has nothing left after start={start} s")
        f = int(.03 * SR); f = min(f, len(m)); m[:f] *= np.linspace(0, 1, f)[:, None]; o = min(int(1.2 * SR), len(m)); m[-o:] *= np.linspace(1, 0, o)[:, None]
        if dur and len(m) < int(dur * SR):   # the video decides the length, not the music
            print(f"WARNING: the music ends at {len(m) / SR:.1f} s of {dur:.1f} s, the rest has no music (start earlier in the track, or take a longer one)"); m = np.vstack([m, np.zeros((int(dur * SR) - len(m), 2))])
        self.mus, self.N, self.fx, self.hits, self.mg = m.copy(), len(m), np.zeros((len(m), 2)), [], music_gain
    T = staticmethod(lambda s: np.arange(int(SR * s)) / SR)
    st = staticmethod(lambda a: np.repeat(a[:, None], 2, 1))
    def pop(self, f=800): t = self.T(.12); return self.st(np.sin(2 * np.pi * np.cumsum(f * (1 + 2 * np.exp(-t * 60))) / SR) * np.exp(-t * 38) * .8)
    def tick(self): t = self.T(.03); return self.st(np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 260) * .5)
    def boink(self, f0=520): t = self.T(.28); f = f0 * (1 + 1.4 * np.exp(-t * 26)); return self.st(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 13) * .8)
    def soft(self, d=.35):
        n = np.random.default_rng(int(d * 1000)).standard_normal(int(SR * d)); t = self.T(d); b, a = ss.butter(2, [800 / (SR / 2), 6000 / (SR / 2)], "band")
        return self.st(ss.lfilter(b, a, n) * np.sin(np.pi * t / d) ** 2 * .35)
    def put(self, x, t, gain=1.0, pan=0.0, hit=False, peak_on=False):
        x = _load(_wav(x)) if isinstance(x, str) else x
        if hit: self.hits.append(t)   # the music dips where the hit is heard
        if peak_on: t -= int(np.argmax(np.abs(x).max(1))) / SR
        i = int(t * SR)
        if i < 0: x, i = x[-i:], 0
        if i >= self.N: return
        x = x[: self.N - i] * gain; self.fx[i:i + len(x), 0] += x[:, 0] * min(1, 1 - pan); self.fx[i:i + len(x), 1] += x[:, 1] * min(1, 1 + pan)
    def render(self, out, lufs=-14.0, ceiling=-1.5):
        duck = np.ones(self.N)
        for t in self.hits:
            i0, i1 = max(0, int((t - .03) * SR)), min(self.N, int((t + .2) * SR)); n = i1 - i0
            if n > 0:
                e = np.full(n, .708); a = min(n, int(.02 * SR)); e[:a] = np.linspace(1, .708, a); r = min(n, int(.08 * SR)); e[-r:] = np.linspace(.708, 1, r); duck[i0:i1] = np.minimum(duck[i0:i1], e)
        mix = self.mus * self.mg * duck[:, None] + self.fx
        def limit(x):
            need = np.minimum(1, 10 ** (ceiling / 20) / (np.abs(x).max(1) + 1e-12)); g = minimum_filter1d(need, size=2 * int(.005 * SR) + 1)
            rel = np.exp(-1 / (.08 * SR)); o = np.empty(len(x)); c = 1.0
            for k in range(len(x)): c = g[k] if g[k] < c else c * rel + (1 - rel) * g[k]; o[k] = c
            return x * o[:, None], o
        def meas(x):
            p = os.path.join(tempfile.mkdtemp(), "m.wav"); sf.write(p, x.astype(np.float32), SR)
            r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
            return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
        for _ in range(2): m2, _g = limit(mix); mix *= 10 ** ((lufs - meas(m2)) / 20)
        mix, g = limit(mix); L = meas(mix)
        print(f"peak {20 * np.log10(np.abs(mix).max()):.2f} dBFS, clipped {int((np.abs(mix) >= .9999).sum())}, limiter {20 * np.log10(g.min()):.1f} dB, {L:.1f} LUFS")
        sf.write(out, mix.astype(np.float32), SR, subtype="PCM_24")

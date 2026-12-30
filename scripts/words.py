# Word timings + speech onsets for a voice-over, so every slam/tap lands on the spoken word.
# Usage: uv run -q --with faster-whisper --with soundfile --with scipy python words.py vo.wav [out.json]
# The file has "words" [{text,start,end}] (also what transcript-cut.mjs reads), "segments" and "onsets".
# Prints each word with its start time, then the measured onsets (speech starting after >=160 ms of silence),
# which are more exact than Whisper's word times right after a pause. Also checks pronunciation: read the transcript.
import sys, json, numpy as np, soundfile as sf, scipy.signal as ss
from faster_whisper import WhisperModel
p = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else p.rsplit(".", 1)[0] + "_words.json"
a, sr = sf.read(p, dtype="float32")
if a.ndim > 1: a = a.mean(1)
x16 = ss.resample_poly(a, 16000, sr).astype(np.float32)
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
res, _ = m.transcribe(x16, word_timestamps=True, beam_size=5, vad_filter=False)
res = list(res); words = [{"text": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for s in res for w in s.words if w.word.strip()]
segs = [(round(s.start, 2), round(s.end, 2), s.text.strip(), [(w.word.strip(), round(w.start, 2)) for w in s.words]) for s in res]
w = int(.02 * sr); e = np.array([np.sqrt((a[i:i + w] ** 2).mean()) for i in range(0, len(a) - w, w)]); on = e > 0.01
onsets = [round(i * .02, 2) for i in range(1, len(on)) if on[i] and not on[max(0, i - 8):i].any()]
json.dump({"words": words, "segments": segs, "onsets": onsets}, open(out, "w", encoding="utf-8"), indent=0, ensure_ascii=False)
for s in segs: print(" ".join(f"{w}@{t}" for w, t in s[3]))
print("onsets:", onsets)

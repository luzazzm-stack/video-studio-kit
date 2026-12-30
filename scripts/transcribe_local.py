# Free offline word transcripts for skills/video-use (replaces its helpers/transcribe.py, which needs a paid ElevenLabs key and uploads the audio).
# Usage: python transcribe_local.py <video or folder> [more...] [--edit-dir DIR] [--language en] [--force]      -> <edit>/transcripts/<name>.json
# A transcript is kept until its sound file changes. Two files with the same name (take1.mov, take1.wav) get take1.mov.json and take1.wav.json.
# Any computer: uv run -q --python 3.12 --with faster-whisper python transcribe_local.py ...     Apple chip, much faster: --with mlx-whisper instead
# Whisper drops many "um" and "uh" and can miss quiet words: check cuts with timeline_view.py. One speaker label only (S0).
import argparse, json, pathlib, re, subprocess
VID = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".wav", ".mp3", ".m4a"}
PROMPT = "Um, uh, so, like, you know... I, I mean, er, hmm."  # keeps more of the hesitations in the text

def words(path, lang):
    try:
        import mlx_whisper
        r = mlx_whisper.transcribe(str(path), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", word_timestamps=True, language=lang, verbose=None,
                                   condition_on_previous_text=False, initial_prompt=PROMPT if lang in (None, "en") else None)
        return r["language"], [(w["word"], w["start"], w["end"]) for s in r["segments"] for w in s["words"]]
    except ImportError:
        from faster_whisper import WhisperModel
        import numpy as np  # decode with ffmpeg: faster-whisper's own reader breaks with new versions of its "av" package
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        seg, info = WhisperModel("small", compute_type="int8").transcribe(np.frombuffer(pcm, np.float32), word_timestamps=True, language=lang, initial_prompt=PROMPT if lang in (None, "en") else None)
        return info.language, [(w.word, w.start, w.end) for s in seg for w in s.words]

def silences(path):  # real pauses (0.3 s or more), measured in the sound: Whisper often stretches a word over a pause
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "silencedetect=noise=-38dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    a = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", e)]; b = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    return list(zip(a, b + [1e9] * (len(a) - len(b))))

def trim(s, e, sil):  # move a word's edges out of a pause
    for a, b in sil:
        if s < a < e and b >= e - 0.05: e = a
        elif a <= s + 0.05 and s < b < e: s = b
        elif s < a and b < e: s, e = (s, a) if a - s >= e - b else (b, e)
    return s, max(e, s + 0.04)

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("paths", nargs="+"); a.add_argument("--edit-dir"); a.add_argument("--language"); a.add_argument("--force", action="store_true"); a = a.parse_args()
    files = [f for p in map(pathlib.Path, a.paths) for f in (sorted(x for x in p.iterdir() if x.suffix.lower() in VID) if p.is_dir() else [p])]
    folder = lambda f: pathlib.Path(a.edit_dir or f.parent / "edit") / "transcripts"; twin = lambda f: any(g != f and g.stem == f.stem and folder(g) == folder(f) for g in files)
    for f in files:
        out = folder(f) / f"{f.name if twin(f) else f.stem}.json"
        if out.exists() and not a.force and out.stat().st_mtime >= f.stat().st_mtime and json.loads(out.read_text(encoding="utf-8")).get("source") in (None, f.name):
            print("cached", out); continue
        out.parent.mkdir(parents=True, exist_ok=True)
        lang, ws = words(f, a.language); sil = silences(f)
        ws = [(t, *trim(float(s), float(e), sil)) for t, s, e in ws]
        W = [{"type": "word", "text": t.strip(), "start": round(float(s), 3), "end": round(float(e), 3), "speaker_id": "speaker_0"} for t, s, e in ws if t.strip()]
        out.write_text(json.dumps({"source": f.name, "language_code": lang, "text": " ".join(w["text"] for w in W), "words": W}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{f.name}: {len(W)} words, {lang} -> {out}")

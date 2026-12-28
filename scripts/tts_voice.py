# Speaks lines in a saved voice, offline and free (Qwen3-TTS, Apache-2.0). Works on any computer: Apple chip (mlx), NVIDIA card (cuda) or plain processor (small model; about 2 min per short line on an old 4-core laptop).
# A voice = a folder with ref.wav (10-20 s of clean speech) and ref.txt (exactly what is said in it). Only voices you may use: made-up ones, or a person who said yes.
# Usage:  uv run -q --python 3.12 --with qwen-tts --with soundfile python tts_voice.py <voice folder> lines.txt OUTDIR [--takes 3] [--language English]
#         Apple chip: uv run -q --python 3.12 --with mlx-audio --with soundfile python tts_voice.py ...
# lines.txt: one line per row -> OUTDIR/01_1.wav, 01_2.wav ... Check the words afterwards with scripts/transcribe_local.py OUTDIR.
import argparse, os, pathlib, sys, time
import numpy as np, soundfile as sf

a = argparse.ArgumentParser(); a.add_argument("voice"); a.add_argument("lines"); a.add_argument("out"); a.add_argument("--takes", type=int, default=3)
a.add_argument("--language", default="English"); a.add_argument("--size", choices=["1.7B", "0.6B"]); a = a.parse_args()
v = pathlib.Path(a.voice).expanduser(); wav, txt = str(v / "ref.wav"), (v / "ref.txt").read_text(encoding="utf-8").strip()
L = [x.strip() for x in pathlib.Path(a.lines).read_text(encoding="utf-8").splitlines() if x.strip()]; os.makedirs(a.out, exist_ok=True); t0 = time.time()

def local(repo):  # the saved copy if there is one (works without internet), else download it once (about 2.5 GB)
    from huggingface_hub import snapshot_download; skip = ["README.md", ".gitattributes"]
    try: return snapshot_download(repo, local_files_only=True, ignore_patterns=skip)
    except Exception: print("downloading the voice model once, about 2.5 GB...", flush=True); return snapshot_download(repo, ignore_patterns=skip)

try:
    import mlx.core as mx; from mlx_audio.tts.utils import load_model
    m = load_model(pathlib.Path(local(f"mlx-community/Qwen3-TTS-12Hz-{a.size or '1.7B'}-Base-bf16")))
    def say(x, seed):
        mx.random.seed(seed); r = list(m.generate(text=x, ref_audio=wav, ref_text=txt, lang_code=a.language.lower(), verbose=False))
        return np.concatenate([np.array(q.audio) for q in r]), r[0].sample_rate
    where = "Apple chip"
except ImportError:
    import torch; from qwen_tts import Qwen3TTSModel
    gpu = torch.cuda.is_available() and torch.cuda.get_device_properties(0).total_memory > 5.5e9; size = a.size or ("1.7B" if gpu else "0.6B")
    m = Qwen3TTSModel.from_pretrained(local(f"Qwen/Qwen3-TTS-12Hz-{size}-Base"), device_map="cuda:0" if gpu else "cpu", dtype=torch.bfloat16 if gpu else torch.float32, attn_implementation="sdpa")
    p = m.create_voice_clone_prompt(ref_audio=wav, ref_text=txt)
    def say(x, seed):
        torch.manual_seed(seed); w, sr = m.generate_voice_clone(text=x, language=a.language, voice_clone_prompt=p, max_new_tokens=int(12.5 * (4 + len(x) / 7))); return w[0], sr
    where = f"{'NVIDIA card' if gpu else 'processor'}, {size} model"
print(f"voice ready on {where} after {time.time()-t0:.0f} s", flush=True)
for i, x in enumerate(L, 1):
    for k in range(1, a.takes + 1):
        t = time.time(); w, sr = say(x, 1000 * i + k); f = os.path.join(a.out, f"{i:02d}_{k}.wav"); sf.write(f, w, sr); print(f"{f}  {len(w)/sr:.1f} s of speech in {time.time()-t:.0f} s", flush=True)

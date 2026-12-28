# APIs and keys

Keys are one-line files in `~/.video-studio-kit/keys/`, loaded via `scripts/keys.py`. Never print or echo them.

| Key file | Provider | Use for video work |
|---|---|---|
| gemini2.txt | Gemini FREE tier (try first; often 429 on image/pro models) | vision review, transcription, JSON breakdowns, Flash models |
| gemini.txt | Gemini PAID  | Nano Banana Pro images (`gemini-3-pro-image-preview`), 3.1 Pro video review, Veo. Paid: price first, then a yes. |
| nvidia.txt | NVIDIA build.nvidia.com | FLUX.1-dev images (free, about 6 s), Llama vision |
| openrouter.txt | OpenRouter | about 35 video models (`gen_video.py --models`, paid per second); free text and vision models |
| fal.txt | fal.ai | every video model there, also Kling (`gen_video.py --via fal`, paid) |

Gemini quick reference (model names drift, so list them first: `GET https://generativelanguage.googleapis.com/v1beta/models?key=…&pageSize=200`):
- **Video or audio understanding:** `generateContent` with `inline_data` (mp4/mp3 ≤ about 20 MB; make a 720p proxy first). Models: `gemini-3.1-pro-preview` (best), `gemini-3.8-flash`, `gemini-3.5-flash` (fast; 503 sometimes, so retry or fall back).
- **Transcribe:** send an mp3 (32 kbps mono) and ask for a verbatim transcript with [mm:ss] timestamps.
- **Images:** `gemini-3-pro-image-preview` with `generationConfig.responseModalities=["IMAGE"]` and `imageConfig {aspectRatio, imageSize:"2K"}`.
- **Veo:** `models/<veo>:predictLongRunning`, then poll the operation, then download the uri with `&key=`.

Local, free and offline:
- Kokoro TTS (onnx, voice `af_heart`; the model files must be re-downloaded from thewh1teagle/kokoro-onnx releases)
- faster-whisper (run it on the strongest machine available)
- BiRefNet / rembg (`scripts/cutout.py`)
- librosa (`scripts/beatgrid.py`)
- CapCut CLI `~/.local/bin/cutcli.exe` for editable drafts. Set `$env:CUT_DRAFTS_DIR`; times are in µs.

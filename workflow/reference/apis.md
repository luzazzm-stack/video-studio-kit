# APIs and keys

Keys are one-line files in `~/.video-studio-kit/keys/`, loaded via `scripts/keys.py`. Never print or echo them.

| Key file | Provider | Use for video work |
|---|---|---|
| gemini2.txt | Gemini FREE tier (used first and alone) | video review, transcription, breakdowns with the Flash models. No pictures, no video, no Pro model. Google may use what you send to improve its products: no private client material |
| gemini.txt | Gemini PAID | pictures (`gen_image.py`, about $0.05), Gemini Omni video (`gen_video.py --via gemini`, about $0.07 a second in 720p), 3.1 Pro review. Price first, then a yes (`--pay-ok`). |
| nvidia.txt | NVIDIA build.nvidia.com | FLUX.1-dev images (free, about 6 s), Llama vision |
| openrouter.txt | OpenRouter | about 35 video models (`gen_video.py --models`, paid per second); free text and vision models |
| fal.txt | fal.ai | every video model there, also Kling (`gen_video.py --via fal`, paid) |

Gemini quick reference (model names drift, so list them first: `GET https://generativelanguage.googleapis.com/v1beta/models?key=…&pageSize=200`):
- **Video or audio understanding:** `generateContent` with `inline_data` (mp4/mp3 ≤ about 20 MB; make a 720p proxy first). Models: `gemini-3.1-pro-preview` (best, paid), `gemini-3.8-flash`, `gemini-3.6-flash` (free tier; 503 sometimes, so retry or fall back).
- **Transcribe:** send an mp3 (32 kbps mono) and ask for a verbatim transcript with [mm:ss] timestamps.
- **Images:** `POST v1beta/interactions` with `model: "gemini-nano-banana-3"` and `response_format {type:"image", aspect_ratio, image_size:"2K"}` (see `scripts/gen_image.py`). The old `...-image-preview` names stopped on 25 June 2026.
- **Video:** `gemini-omni-1.2-flash`, also `v1beta/interactions` (see `scripts/gen_video.py`). Veo stopped in the Gemini API on 22 Oct 2026; it still exists over OpenRouter and fal.

Local, free and offline:
- Kokoro TTS (onnx, voice `af_heart`; the model files must be re-downloaded from thewh1teagle/kokoro-onnx releases)
- faster-whisper (run it on the strongest machine available)
- BiRefNet / rembg (`scripts/cutout.py`)
- librosa (`scripts/beatgrid.py`)
- CapCut CLI `~/.local/bin/cutcli.exe` for editable drafts. Set `$env:CUT_DRAFTS_DIR`; times are in µs.

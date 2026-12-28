# One job, one tool

Every tool here runs on **the computer the kit is installed on** (Windows, Mac or Linux). No other machine is needed. Pick the tool from this table. Do not install a second one for the same job; replace a row only when a test shows that the new one is better.
Last review: 29 Dec 2026 (about 45 projects looked at, 7 tested).

| Job | Tool | Notes |
|---|---|---|
| Watch a reference (link or file) | **`crv`** (claude-real-video) | `crv "<link or file>" -o out --grid --why "..."` gives frames at every scene change + transcript, offline. Frame sheet of a local file: `scripts/sheet.py` |
| Raw takes to a finished cut (vlog, trek, interview) | **`skills/video-use`** | Transcript: `scripts/transcribe_local.py` (free, offline). How to start its helpers: the kit note at the top of its SKILL.md |
| Editable CapCut project for the user | `cutcli` (cutcli.com, optional) | only when the user asks for a CapCut project |
| Designed graphics up to 60 s / over 60 s | HyperFrames / Remotion | effects and blocks: `hyperframes-registry` first |
| User clicks the frame to change it | huashu-motion (`om`) | |
| Talking cartoon or anime character | **`skills/2d-animation`** | Drawings from an image tool (Google Flow, see `reference/generators.md`), code moves them, lip sync. Voice: any WAV, so also a favorite voice. Plan 30-45 drawings for 15 s. Stick figures should work the same way (not tested) |
| Real 3D objects, rooms, camera moves | **Blender**, without its window | `blender -b --factory-startup -P scene.py` (path: `python setup/doctor.py`; install: `python setup/tools.py --blender`). One job at a time. Computer without a strong graphics card: Eevee instead of Cycles, few samples, 720p test first |
| One exact 3D object, as a model | **Sculta** (`npx -y sculta-3d`) | text to a checked `.glb` in seconds, no graphics card. It makes the model; Blender or three.js films it. Tested: alarm clock, 11 parts, 7 s, opens in Blender |
| Ready 3D props | **Polyfork** (free, low-poly) | how and rules: `types/3d.md`. Tested: opens in Blender |
| Shots that must look filmed | **`scripts/gen_video.py`** | every AI video model in one command: installed (ComfyUI), hosted (OpenRouter, Gemini, fal), price first. Then `reference/generators.md` "Direct the shot first" + `skills/ai-video-director`. Websites with free credits: in the browser |
| Which method for this prompt | `workflow/ROUTER.md` | |
| Voice | saved voices in `~/.video-studio-kit/voices/` with `scripts/tts_voice.py`; none there: Kokoro (`scripts/tts_kokoro.py`) | `tts_voice.py` = Qwen3-TTS, free, offline, business use allowed; it chooses Apple chip, NVIDIA card or plain processor by itself (processor is slow). A voice = folder with `ref.wav` + `ref.txt`; only made-up voices or people who said yes |
| Music made for the video | `skills/huashu-motion` (`om sound`), with real instruments | with singing, or a style it can't play: ACE-Step 1.5 (github.com/ACE-Music/ACE-Step-1.5, MIT, from 4 GB graphics memory, or free at acemusic.ai). ACE-Step is not tested by us |
| Cut a person out of a picture | `scripts/cutout.py` | video with hair, glass or motion blur: Corridor Key 2.0 (github.com/nikopueringer/CorridorKey2.0), NVIDIA RTX 30 or newer. Your videos are yours to sell; the tool itself may not be sold or built into a paid product. Not tested by us |
| Sound effects: choose and place | `skills/sound-effects` | more real sounds: openverse.org, filter CC0 |
| Sound: listen and judge | **`earshot`** | `earshot timeline film.mp4`, `earshot critique film.mp4`, `earshot describe x.wav`, `earshot realness x.wav`. Use it as ears, not to make sounds |
| Split speech, music, noise in a clip | aidemos.meta.com/segment-anything (website) | not tested by us; the clip is uploaded, so ask first |
| Map with a route | `types/map-route.md` | quick version: mult.dev (website) |

Times on a weak laptop (measured 29 Dec 2026: 4 cores, 8 GB memory, no graphics card, Windows). Use them for honest estimates; a strong computer is much faster:
- HyperFrames 1080x1920: 3 s of simple motion = 53 s, plus about 1 min start. Real scenes: about 15-20 min per 30 s.
- Raw-footage edit (video-use): 7.4 s clip with captions = 1 min 30 s. 2D cartoon example with downloads = 2 min 17 s.
- `crv`: 57 s film = 1 min 53 s. `earshot timeline`: whole 57 s film = 8 min 38 s with other jobs running; so check only the important part: `--from 40 --to 57 --detail low` = 1 min 28 s.
- Saved voice (`tts_voice.py`): start 1 min, then 1-2.5 min per short line (first time: 2.5 GB download). Kokoro: one line in 22 s, start included.
- Blender: first frame about 50 s, then 3-13 s per simple 720p frame. A 10 s shot at 24 fps can take 15-50 min: keep 3D shots short, render in the background.
- `crv` prints an ad for a paid version at the end: ignore it.

Not installed or something fails: `python setup/doctor.py` says what is missing and how to fix it. Windows: set `PYTHONUTF8=1` before Python tools.
Mac: the plain Homebrew ffmpeg cannot burn subtitles, use `ffmpeg-full`.

## Websites for a quick look or asset (nothing installed, ask before uploading)
geometric-art.com (dither, pixel and geometry effects on photos and video) | flim.ai (film stills for a mood) | github.com/siddharthvaddem/openscreen (screen recording with automatic zoom on the cursor)

## Looked at and left out (do not add again without a new reason)
| Project | Why not |
|---|---|
| Cinetic | same job as huashu-motion + motion-doctrine; built around moving words, the user wants objects |
| OpenMontage, OpenTV, Bloodshot | whole studios that repeat this kit; OpenTV needs paid models and lives from templates; Bloodshot is version 0.1 |
| Stickman Video Director, Limo Opus Car, Animos, PaperAnimator, Pixominia, Pixflow, PSDLY | ready-made styles and templates; this kit has none on purpose |
| claude-animation (code-drawn), Claude Animation Base | tested / read: the first looks like clip art; the second is one mascot and slow |
| Mesh Avatar Studio, See-through | only for one drawing that breathes and talks; 2d-animation covers it |
| claude-watch, claude-video | same as `crv`, but speech without captions needs a cloud key or an extra install |
| foley, real-sound (skill) | same job as `sound-effects`; earshot itself is the new part |
| DaVinci Resolve MCP, capcut-cli | the cut is made in code; cutcli already makes CapCut projects |
| Caramel-2, VoiceStudio, ElevenLabs copies | voice job is taken; VoiceStudio's default model is not for business use |
| Forma (3D in Rust) | not found at its source; Sculta does the job |
| Omnivoice, Open Higgsfield, ChatCut, VEED, Opus | voice, AI video and editing jobs are taken; most are paid websites |
| Libraries of prompts and "viral" launch videos (theaotp, the 389 Opus videos) | templates; this kit has none on purpose |
| UniMate, Anymove, Audio2Face-3D, Wan Animate | movement for 3D characters, need a strong NVIDIA card; look again when a job needs a rigged creature |
| Openjutsu | puts a face into someone else's video |
| Autodesk Flow Studio, Rodin, CSM, 3DFY, Mask Prompter | paid or old, the same job as a row above |
| ToonCrafter, Miora, OpenArt Director, Replit Animate, Figma Weave, Spline, Apob, Soundverse | old, paid, in beta, or the same job as a row above |

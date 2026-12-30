# One job, one tool

A **job** here is one kind of work inside a film (one shot, the voice, the joins), not the whole film. A good film normally uses several rows of this table: choose per shot in `workflow/ROUTER.md`.

Every tool here runs on **the computer the kit is installed on** (Windows, Mac or Linux). No other machine is needed (the websites and ChatCut in the Alternatives table are the exceptions, and are marked). Pick the tool from this table. Do not install a second one for the same job; replace a row only when a test shows that the new one is better.
Last review: 29 Dec 2026 (about 45 projects looked at, 7 tested; 12 more added the same day, see "Alternatives" below).

| Job | Tool | Notes |
|---|---|---|
| Watch a reference (link or file) | **`crv`** (claude-real-video) | `crv "<link or file>" -o out --grid --why "..."` gives frames at scene changes + transcript. It can miss text cards and the last screen, so make a frame sheet too. A link is downloaded, and the first run fetches the speech model. Frame sheet of a local file: `scripts/sheet.py` |
| Raw takes to a finished cut (vlog, trek, interview) | **`skills/video-use`** | Transcript: `scripts/transcribe_local.py` (free, offline). How to start its helpers: the kit note at the top of its SKILL.md. A hosted editor with a timeline: ChatCut, see Alternatives |
| Editable CapCut project for the user | `cutcli` (cutcli.com, optional) | only when the user asks for a CapCut project. Changing a project that already exists: `capcut-cli`, see Alternatives |
| Designed graphics up to 60 s / over 60 s | HyperFrames / Remotion | effects and blocks: `hyperframes-registry` first |
| User clicks the frame to change it | huashu-motion (`om`) | |
| Talking cartoon or anime character | **`skills/2d-animation`** | Drawings from an image tool (Google Flow, see `reference/generators.md`), code moves them, lip sync. Voice: any WAV, so also a favorite voice. Plan 30-45 drawings for 15 s. Stick figures should work the same way (not tested) |
| Real 3D objects, rooms, camera moves | **Blender**, without its window | `blender -b --factory-startup -P scene.py` (path: `python setup/doctor.py`; install: `python setup/tools.py --blender`). One job at a time. Computer without a strong graphics card: Eevee instead of Cycles, few samples, 720p test first |
| One exact 3D object, as a model | **Sculta** (`npx -y sculta-3d`; formerly called Forma) | text to a checked `.glb` in seconds, no graphics card. It makes the model; Blender or three.js films it. Tested: alarm clock, 11 parts, 7 s, opens in Blender |
| Ready 3D props | **Polyfork** (free, low-poly) | how and rules: `types/3d.md`. Tested: opens in Blender |
| Shots that must look filmed | **`scripts/gen_video.py`** | every AI video model in one command: installed (ComfyUI), hosted (OpenRouter, Gemini, fal), price first. Then `reference/generators.md` "Direct the shot first" + `skills/ai-video-director`. Websites with free credits: in the browser |
| People and faces that act | `workflow/types/people.md` | bent joints, sliding feet, balance: `scripts/pose_check.py` (runs in Blender) |
| Check the finished film | `scripts/qa.py` + a fresh reviewer (`workflow/REVIEW.md`) | the script finds faults, the reviewer finds boring, generic and unclear |
| Which tool for which shot | `workflow/ROUTER.md`, `scripts/plan.py` | several tools in one film: `workflow/JOINING.md` |
| Voice | saved voices in `~/.video-studio-kit/voices/` with `scripts/tts_voice.py`; none there: Kokoro (`scripts/tts_kokoro.py`) | `tts_voice.py` = Qwen3-TTS, free, offline, business use allowed; it chooses Apple chip, NVIDIA card or plain processor by itself (processor is slow). A voice = folder with `ref.wav` + `ref.txt`; only made-up voices or people who said yes. Dub a video into another language, or live dictation: VoiceStudio, see Alternatives |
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

## Alternatives (added 29 Dec 2026)
The main tool for each job stays in the table above. Use one of these only when the "Pick it when" column fits. Skills are downloaded by `python setup/skills.py`; the rest is optional and is never installed by default. Honest limits are in the "Needs and limits" column.

| Job | Tool | Pick it when | Needs and limits | Licence | Tested by us |
|---|---|---|---|---|---|
| Launch film, kinetic type, feature update | `skills/cinetic-studio` (Cinetic) | words and ink should lead the film and you want its sound plan and review steps; HyperFrames stays the engine for ordinary graphics | Python 3.10+ and ffmpeg. Its drawing tools: `pip install numpy scipy skia-python uharfbuzz opencv-python-headless`. Its second skill `cinetic` (a Remotion kit) is not downloaded: Remotion is already here | MIT | yes: 8 s study as sheet and clip |
| Stick figure or whiteboard film, faceless channel | `skills/directing-stickman-videos` | the prompt says stickman, stick figure or whiteboard explainer, many videos in one style. A talking character stays with 2d-animation | Node 20+, ffmpeg. Needs an image tool for art; some routes use paid APIs (APIMart, Gemini): ask first. We left out 700 MB of its sounds, music and art (the folders of styles B4, B5, B6, B8 and B10), so those five styles will not work fully; the others should. It has 20 ready styles: pick the look, never copy a past film | MIT; its bundled sounds have their own licences and are not downloaded | partly: install and `doctor` pass. Its sample project needs one of the five style folders we leave out, so it could not pass; test with style B7 or B9 (not done yet) |
| Storybook or explainer drawn fully in code (ants, beans, brush and watercolour) | `skills/claude-animation` | the film must be drawn by code only, frame exact, with sound made by code, no image tool and no AI. An earlier test (28 Dec) found simple clip art in people; our 5 s ant template looked like a clean storybook picture. Not for characters that must look drawn by an artist | Node 20+, ffmpeg. One library: `python setup/tools.py --animation` (run it again after a skills update). Kit fix: the template imported its library with a Windows path that Node refuses; setup/skills.py repairs that | MIT | yes: 5 s template film |
| Hand-painted look with one mascot | Claude Animation Base (starter project) | you want its painted brush look and its animation guide, and one mascot (Clawd, the Claude Code character) is fine or you will draw your own | `python setup/tools.py --animation-base` (Node 20+, ffmpeg, Chromium or Chrome). Run `node render.mjs ... --chrome=<Chromium path> --soft-gl` (on Windows it would pick your normal Chrome by itself). Slow: 2 minutes for a 2-picture sheet without a graphics card. Do not use Clawd in client work without checking | MIT | yes: 2-picture sheet |
| One drawing as a blinking, talking avatar (live, stream, web) | `skills/mesh-avatar-studio` | one illustration must blink, talk and turn its head as a reusable avatar. A cartoon scene with a story stays with 2d-animation | The skill fetches the studio itself (`npx create-mesh-avatar-studio`, into your home folder). Node 22.17+, Git, Python 3.10+, uv, Chromium. About 30 min per avatar. The one-command Codex route sends the picture to OpenAI for eyes and mouths: it asks first | MIT; the sample character Miko has its own terms | partly: rendered the sample avatar in 21 poses; did not make a new avatar |
| Paper cut-out look on a photo | paperanimator.com (website) | a quick paper edge or fold-out on a photo or a text. A whole paper world in code stays with SVG layers (`types/cartoon-2d.md`) | Needs an account. Free: 1 credit and 3 watermarked renders per 24 h. A clean 720p export costs credits (from $2.99 for 5); 1080p and transparent video need PRO (about $3.49 a month as shown). Ask before uploading any photo | proprietary website | no: needs a sign-up |
| Dub a video, dictate, many languages | VoiceStudio (app) with `skills/voicestudio` | the job is dubbing into another language or live dictation. Plain voice-over stays with `tts_voice.py` | Desktop app from github.com/debpalash/VoiceStudio/releases (about 190 MB, models extra). **Default voice model OmniVoice is non-commercial (CC-BY-NC). For business pick an Apache-2.0 engine, for example Qwen3-TTS (the model `tts_voice.py` uses); the app has not reviewed it, so read its model card.** Do not `pip install voicestudio-cli`: that is another product | AGPL-3.0 for the app; each model has its own | partly: its server from source on Windows, processor only, spoke one line (8 s of speech in 25 s). The unsigned Windows installer can be blocked by Application Control; then run the source, do not bypass it. Dubbing and the desktop window not tested |
| Change an existing CapCut or JianYing project by command | `skills/capcut-edit` + `npx -y capcut-cli` | the user already has a CapCut project (captions, timing, speed, cut long to short). New project from scratch: `cutcli` | Node 18+. Close the project in CapCut first. `capcut quickstart` writes into your real CapCut project list unless you add `--drafts <folder>`. Versions: tested by the author on CapCut 6.2.8; 9.5 reported working; 10.x drafts are reported as rejected by the app; JianYing 6+ files are encrypted and cannot be edited | MIT | yes: made a draft with captions and a preview clip; not opened in the CapCut app |
| Hosted or desktop AI editor with a timeline | ChatCut (chatcut.io) | the user already has a ChatCut account and wants an editable timeline in its visual editor, or its AI dubbing, avatars and generated clips from credits. Raw takes to a cut for free stays with `video-use` | Account needed. Free plan: free credits at signup, 1080p local export, 5 free transcription hours once. Paid from $25 a month ($21 billed yearly) for 100 credits; 4K export and AI generation use credits: **ask for a yes before any paid step**. Web version uploads your footage to their servers; the Desktop app keeps media local, but anything that uses credits runs on their servers. The kit never signs in or uploads for you | the plugin is Apache-2.0; the editor is ChatCut's own product | no: needs a sign-up and an upload |

### Optional installs (the user runs these; the kit never registers MCP servers for you)
```
# ChatCut (needs ChatCut Desktop; its own installer is a script from their site)
claude plugin marketplace add https://github.com/ChatCut-Inc/agent-plugin.git#main
claude plugin install chatcut@chatcut-inc
# CapCut by command, nothing to install; always point it at a folder you chose
npx -y capcut-cli doctor -H
npx -y capcut-cli quickstart my-draft --video clip.mp4 --srt captions.srt --drafts ./drafts --template bundled
# the two animation extras
python setup/tools.py --animation
python setup/tools.py --animation-base
```

## Websites for a quick look or asset (nothing installed, ask before uploading)
geometric-art.com (dither, pixel and geometry effects on photos and video) | flim.ai (film stills for a mood) | github.com/getopenscreen/openscreen (the old address is archived; screen recording with automatic zoom on the cursor) | paperanimator.com (paper cut-out look on a photo, needs an account, see Alternatives)

## Looked at and left out (do not add again without a new reason)
The user added 9 of the earlier "left out" tools on 29 Dec 2026 and overruled the old reasons; they are in the table above. Forma is the old name of Sculta (already in the kit).
| Project | Why not |
|---|---|
| OpenMontage, OpenTV, Bloodshot | whole studios that repeat this kit; OpenTV needs paid models and lives from templates; Bloodshot is version 0.1 |
| Limo Opus Car, Animos, Pixominia, Pixflow, PSDLY | ready-made styles and templates; this kit has none on purpose |
| claude-watch, claude-video | same as `crv`, but speech without captions needs a cloud key or an extra install |
| foley, real-sound (skill) | same job as `sound-effects`; earshot itself is the new part |
| Caramel-2, ElevenLabs copies | voice job is taken |
| See-through, ToonCrafter | only for anime or cartoon drawings; See-through stopped with a library error (CUBLAS, torch 2.15) on a 6 GB card, ToonCrafter was not run; taken out by the user on 29 Dec 2026 |
| DaVinci Resolve MCP | needs the paid Studio edition of Resolve; taken out by the user on 29 Dec 2026 |
| Omnivoice, Open Higgsfield, VEED, Opus | voice, AI video and editing jobs are taken; most are paid websites |
| Libraries of prompts and "viral" launch videos (theaotp, the 389 Opus videos) | templates; this kit has none on purpose |
| UniMate, Anymove | body movement for 3D characters, need a strong NVIDIA card; look again when a job needs a rigged creature |
| Audio2Face-3D | moves a 3D **face** from a voice, needs a strong NVIDIA card; look again when a 3D person must talk |
| Wan Animate | puts a movement onto a person in a **2D video**, needs a strong graphics card; look again when a filmed person must be replaced |
| Openjutsu | puts a face into someone else's video |
| Autodesk Flow Studio, Rodin, CSM, 3DFY, Mask Prompter | paid or old, the same job as a row above |
| Miora, OpenArt Director, Replit Animate, Figma Weave, Spline, Apob, Soundverse | old, paid, in beta, or the same job as a row above |

---
name: video-studio-kit
description: Makes ANY kind of video from one prompt - 3D, 2D cartoon, anime, paper, abstract loops, map stacks and routes, motion graphics, explainers and charts, website and app promos, ads, tutorials and screen demos, music videos, talking heads, footage reels, slideshows, captions, replicas of a reference, and AI video from models installed on this computer (ComfyUI), hosted ones (Veo, Seedance, Wan, Kling, Runway and others by API) or free websites in the browser. Picks the right tool for each part, runs the whole job (idea, script, voice, music, build, stills, test, render, quality check, delivery) and asks before spending money. Use it whenever the user asks to make, edit, remake, animate or improve a video, promo, ad, reel, explainer, animation, 3D shot, motion graphic, loop, visualizer, cover or captions, or to set up a computer for video work. Works in Claude Code and opencode.
---

# Video Studio Kit

One skill for the whole job, for any video type: ask the type → intake → assets → script and shots → **a tool for each shot** → voice/music → build → stills OK → test → render → QA → deliver. The universal steps are in `workflow/WORKFLOW.md`; each video type has its own playbook in `workflow/types/`. Read `workflow/WORKFLOW.md`, `workflow/CRAFT.md` (editing, sound and framing rules) and the chosen playbook at the start of every video job, and pick tools from `workflow/TOOLS.md`. This file is the map.

**Two rules that decide if the film is good:**
- **Choose the tool per shot, never per film** (`workflow/ROUTER.md`). "A 3D video" may still need generated, filmed and code-made shots, and layers from several tools inside one shot. How to make them look like one film: `workflow/JOINING.md`.
- **Keep coming back.** Every job has a `PLAN.md` (`python KIT/scripts/plan.py new P`). Read it again after every chat summary, when a tool changes and when the user complains, then open the guide it names (`workflow/ROUTER.md`, section 6). Having read the kit at the start is not using the kit. Asked "are you using the kit?", answer from `PLAN.md`: which guides were opened, and which were not.

`KIT` below means this skill's own folder (the folder this SKILL.md is in).

## Works on one computer; personal things stay outside
- Everything runs on the computer the kit is installed on. Never look for another machine by yourself.
- **Read `~/.video-studio-kit/PERSONAL.md` first if it exists** (this user's brands, saved voices, faster machines, own rules). It wins over the kit. No such file: just go on.
- New personal facts (a brand card, a voice, a machine, a path) are written there, never into this kit: the kit is shared with other people.
- Weak computer: one heavy job at a time, 720p test first, long renders in the background with an honest time estimate.

## 0. First run on a machine (always check)

Run `python KIT/setup/doctor.py` (Windows may need `py -3.12`). If anything REQUIRED is missing, run the installer and re-check:
- Windows (PowerShell): `powershell -ExecutionPolicy Bypass -File KIT/setup/install.ps1`
- macOS / Linux: `bash KIT/setup/install.sh`

The installer is idempotent. It installs Node 22, ffmpeg, Python 3.12, uv, Git and Chrome; edge-tts (voice); the Kokoro voice model (~340 MB); playwright-core (site screenshots); Python audio/ML deps; the listening and watching tools (`earshot`, `crv`); the newest version of every skill in `setup/sources.json` (HyperFrames, Remotion, GSAP and others, each from its own repo); and HyperFrames, with telemetry off. Blender only on request (`python KIT/setup/tools.py --blender`). It also links this kit and every skill into BOTH `~/.claude/skills` (Claude Code) and `~/.config/opencode/skills` (opencode), never overwriting a skill that is already there. Tell the user in one line what was installed. Never install anything else without asking.

API keys are optional (OpenRouter and fal video models, Gemini review/images/video, NVIDIA FLUX). They are one-line files in `~/.video-studio-kit/keys/` (openrouter.txt, fal.txt, gemini.txt, nvidia.txt). Never print them and never put them in this kit.

## 1. Ask the video type first (every job starts here)

Before any research or building, **ask the user what kind of video they want, as a choice menu**. Use the harness's interactive question tool: Claude Code `AskUserQuestion` (list the options; the user can also type "Other"); opencode its question/ask tool; if there is none, post a numbered list in chat. The user may pick **one or combine several** (for example footage reel + map). If the request already describes the video, do not show the menu: use `workflow/ROUTER.md`, say the plan in a few lines and go on. The type chooses the questions, the rhythm and the quality rules; it does not choose the tool. Note: `AskUserQuestion` shows at most 4 options per question, so either ask two questions (group first: "Promo or ad" / "Footage or music" / "People or explainer" / "3D, 2D, abstract, map, AI, slideshow, replica, captions or my own idea", then the exact type) or post the 16-item numbered menu in chat and let the user reply with numbers or their own idea.

Menu (use these exact labels):
1. UI promo (website / app)
2. Paid ad
3. Footage reel (travel, events)
4. Beat-sync / music video
5. Talking head / testimonial
6. Explainer
7. AI-generated story
8. Map, route or map stack
9. Slideshow / photo
10. Replica of a reference
11. Captions / subtitles
12. 3D (product, object, logo, room)
13. 2D cartoon, anime, stick figure, paper
14. Abstract, loop, visualizer
15. Screen demo / tutorial
16. Other: describe your own idea

## 2. Pick the playbook (rhythm and rules; the tools are chosen per shot in `workflow/ROUTER.md`)

| The user wants | Open |
|---|---|
| A promo for a website, app or product, built from its real UI | `workflow/types/ui-promo.md` |
| A paid social ad, 6/15/30 s, hook variants | `workflow/types/ad.md` |
| A reel cut from real travel, trek or event footage | `workflow/types/footage-reel.md` |
| An edit cut to a song, lyric video, visualizer | `workflow/types/music-video.md` |
| An interview, testimonial, guest review, founder message | `workflow/types/talking-head.md` |
| A motion-graphics explainer, tutorial, chart or data story (over 60 s uses Remotion) | `workflow/types/explainer.md` |
| A story made of AI-generated clips | `workflow/types/ai-story.md` |
| A 3D terrain, route, globe, map or layered map stack | `workflow/types/map-route.md` |
| A video from photos or slides | `workflow/types/slideshow-photo.md` |
| "Make it exactly like this video" | `workflow/types/replica.md` |
| Captions or subtitles on a video | `workflow/types/captions-subtitles.md` |
| A 3D product, object, logo, room or camera move | `workflow/types/3d.md` |
| A cartoon, anime, stick figure, paper or line-drawing film | `workflow/types/cartoon-2d.md` |
| Abstract pictures, a loop, a background, a visualizer | `workflow/types/abstract.md` |
| A screen recording, tutorial or how-to | `workflow/types/screen-demo.md` |
| Any shot with a person or creature that acts (add it to the playbook above) | `workflow/types/people.md` |
| Anything else, a new idea, or no type fits | `workflow/types/custom.md` (ask 4–6 questions, map to the nearest playbooks, one-page plan, then run the pipeline) |

**Combine rule:** most films mix. Open the playbook or guide of every tool in `PLAN.md`, build each shot by its own rules, and join them with `workflow/JOINING.md`. Where two playbooks disagree, the user's words win, then the stricter quality rule. After an approved custom video, offer once to save the method as a new `workflow/types/<name>.md` plus a row in this table.

## 3. Golden rules (each one learned from a rejected video; the playbooks add type-specific ones)

1. **Ask, don't assume.** Ask short questions for what is missing: subject/URL, purpose, length (default under 60 s, 9:16), voice, references. Never fill gaps from old notes. "Make it yourself" means *you* do the work, not "skip the checks".
2. **The user approves every stage:** type → script or shot list → stills/storyboard (side by side with the reference if there is one) → a short test with sound → full render. Show stills before any render, every time. For batches: one finished sample first.
0. **No templates, ever.** This kit is tools and how to use them, not looks to reuse. Every video gets its own idea, look, layout, type and motion, made from this user's need, subject and style. Do not copy or restyle a past video, a frame preset, a cover design or an `om` template. When the look is open, invent 3-4 clearly different directions, each with its own main object or metaphor, and show them as real key frames for the user to choose. The timing tables in the playbooks are guides for pacing, never a fixed scene list. Only exception: the user asks to match a named video.
3. **Match the user's references and brand.** Match an earlier video only when the user names it. A new style means a new idea, not new colours on the old one, and never generic AI-slop design (gold serif italics, glow gradients, screenshots pasted in phone frames, slow fades, empty space). Watch references as frame sheets; never rebuild from a text description.
4. **Use the subject's own look and real media:** its real colours and font (`scripts/site_style.js`) and the user's own photos and footage. No stock footage unless asked. Never show a generated picture as the user's real product, place, guest or result. Generated shots for things nobody can film (a dream, a character, the past, a mood) are allowed when they are in the plan the user approved. Never pick footage folders yourself; ask.
5. **Sharp media only:** short side at least 1080 px, no upscaling beyond about 1.2×, no grainy, over-saturated or compressed clips. Inventory the assets before forming the idea.
6. **Only verified facts** (from the live site, documents or the user), no invented numbers or route data. Show anything derived (e.g. 10% of a price) to the user.
7. **Fill the frame or use space on purpose:** no accidental empty areas; negative space only when it carries meaning.
8. **Advertise what was asked:** a website promo sells the website's features, not the products on it; do not swap the agreed concept for another format.
9. **Music and voice are the user's choice:** offer 3 tracks as previews, or none; a man's voice when asked for one; check pronunciation (spell URLs out). Silent videos are fine.
10. **Spend only with a yes:** paid APIs and credits (image and video generators, the strong Gemini model) need the cost stated and an OK first. Our scripts show the price and stop without `--pay-ok <most dollars>`; never add that flag, or `--price-unknown-ok`, by yourself. A paid clip that was interrupted: `gen_video.py out.mp4 --resume`, never a second start.
11. **Render where the user said, one render at a time on a weak laptop, never unasked.** Report honestly, watch long renders yourself (background job + notify), never "tell me when". Open results on the user's screen.
12. **The maker does not judge the own work.** Before anything is shown as finished: `qa.py` without FAIL, and a fresh reviewer that knows nothing (`workflow/REVIEW.md`). "Not measured" is not "good".

## 4. Workflow at a glance (details: `workflow/WORKFLOW.md`; steps marked optional depend on the type)

| Step | What | Tools |
|---|---|---|
| 1 Choose + intake | what is the film about, or the type menu; then the playbook's questions | `workflow/types/*.md` |
| 2 Research / assets | facts, look, screens, footage inventory, references as frame sheets | `site_shots.js`, `site_style.js`, `sheet.py video` |
| 3 Script / shot list | energy curve (hook ≤3 s, burst, hero on the drop), beat table with timings, script check (`workflow/REVIEW.md`), user OK; 3 directions as key frames when the look is open | `skills/storycraft`, `skills/huashu-motion/references/rhythm.md`, `om still` |
| 3b A tool for each shot | `PLAN.md`: tool, reason, second choice, guide, layers, join. Must say PASS before building | `workflow/ROUTER.md`, `workflow/JOINING.md`, `scripts/plan.py` |
| 4 Voice (optional) | saved voices (`tts_voice.py`), else edge-tts (male: en-GB-RyanNeural) or Kokoro (female: af_heart); word timings + onsets | `tts_edge.py`, `tts_kokoro.py`, `words.py` |
| 5 Music + sound (optional) | 3 candidates, cut on the track's own bars and ending, previews, SFX; optional composed original | `music_candidates.py`, `beatgrid.py`, `om beats --bars`, `mix.py`, `sfxmix.py`, `om sound` |
| 6 Build | shot by shot, each with its tool from `PLAN.md`: huashu-motion when the user wants to click the frame to change it (`om studio`); HyperFrames up to 60 s; Remotion over 60 s; Blender for real 3D; ffmpeg-only for footage cuts; `gen_video.py` for AI shots (installed, hosted or browser) | `skills/hyperframes*`, `skills/remotion-*`, `skills/ffmpeg-skill`, `skills/ai-video-director`, `skills/motion-doctrine`, `skills/cut-the-curve`, `skills/gsap` |
| 7 Stills / storyboard | `npx hyperframes snapshot --at …`; sheet + side-by-side with the reference; user OK | `sheet.py stills/compare` |
| 8 Test | 5–7 s with real sound (all music previews joined) | `hyperframes render`, ffmpeg concat |
| 9 Full render | only on the user's go (about 16 min per 30 s on a weak laptop) | `hyperframes render --quality standard` |
| 10 QA | strict check (can say no), a fresh reviewer (`workflow/REVIEW.md`), `earshot timeline` + `critique` on the finished file (the ears), frame sheet, −14 LUFS, peak −1.5 dBFS, no FAIL left, dead stretches fixed | `qa.py`, `sheet.py video`, `om qa --sheet 4` |
| 11 Deliver (+ optional cover, caption SEO, post) | files, summary; cover + phone posting for social | `workflow/SOCIAL-POSTING.md`, `scripts/phone/*` |

## 5. Skills: open the one the step needs

`skills/<name>/…` in this kit = `~/.video-studio-kit/skills/<name>/…`, where setup downloaded it. Only `skills/storycraft` is inside the kit. The installer also links them all as normal skills. Missing one, or want the newest versions: `python KIT/setup/skills.py` (sources: `setup/sources.json`).
- `hyperframes` (read first for any HyperFrames build; its `references/types/` cover launch, explainer, music, data, vertical, 3D, character), `hyperframes-cli` (init/check/snapshot/render), `hyperframes-registry` (~450 ready blocks: maps, globes, transitions, captions; search it before hand-building)
- `motion-doctrine` (gateway motion law, read before composing), `cut-the-curve` (seams/transitions catalogue), `seam-craft`, `gsap`
- `media-use` (music, SFX, voice, images, cutouts, colour grading, transcripts), `sound-effects` (CC0 SFX kit + sound-pass method), `ffmpeg-skill` (one command for common edits, `npx -y ffmpeg-skill`; anything else: plain `ffmpeg`)
- `video-use` (raw takes to a finished cut: word-exact cuts, colour, captions, a self-check at every cut; use it with `scripts/transcribe_local.py`), `2d-animation` (talking cartoon or anime characters from drawings, with lip sync)
- Also downloaded, used only when the prompt fits (when and limits: "Alternatives" in `workflow/TOOLS.md`): `cinetic-studio` (launch films, kinetic type), `directing-stickman-videos` (stick figure and whiteboard films), `claude-animation` (storybook drawn in code), `mesh-avatar-studio` (one drawing as an avatar), `capcut-edit` (existing CapCut projects), `voicestudio` (dubbing app). ChatCut and paperanimator.com need an account: ask the user first
- `storycraft` (story structure, silent storytelling, editing and music rules, AI-video production, 40-rule QA), `ai-video-director` (prompts for AI video generators), `slideshow` (a live presenter deck, not a rendered video)
- `huashu-motion` (MIT, CLI `om`): click-the-frame editor, measured rhythm rules (`references/rhythm.md`), director method, music fitting on bars, composed music, motion QA (start with `om new`, which is blank; do not use its ready-made templates); setup notes at the end of `workflow/WORKFLOW.md`
- `video-shotcraft`: 124 shot recipe cards (`references/shots/<category>/`) to borrow moves from; its Remotion pipeline is 16:9 only
- `remotion-best-practices`, `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-render` (use Remotion for videos over 60 s)

## 6. Our scripts (`KIT/scripts`, run Python ones with `uv run -q --with … python`)

| Script | Job |
|---|---|
| `site_shots.js` / `site_style.js` | clean phone+desktop screenshots of real pages / the site's real colours, fonts, logo |
| `tts_voice.py` | lines in a saved voice, offline and free, on any computer (Qwen3-TTS) |
| `tts_edge.py` / `tts_kokoro.py` | voice-over → `vo.wav` + `vo_segments.json` (the beat sheet) |
| `gen_video.py` | AI video from any model: installed (ComfyUI), OpenRouter, Gemini, fal. `--ways` shows what works here, `--models` the prices; paid clips need `--pay-ok` |
| `transcribe_local.py` | free offline word transcripts of raw footage for `skills/video-use` (measures real pauses) |
| `words.py` | Whisper word times + measured speech onsets (land each slam on the word; also checks transcripts) |
| `music_candidates.py` / `beatgrid.py` | list + download Mixkit tracks, tempo/best window/drops for any track |
| `mix.py` (+ `sfxmix.py`) | music ducked under the VO + SFX cues → final −14 LUFS mix |
| `sheet.py` | stills grid, stills-vs-reference comparison, video frame sheets |
| `qa.py` | strict check of the finished film: PASS / FAIL / LOOK / NOT MEASURED, spoken words against the script, frame sheet |
| `pose_check.py` | runs in Blender: joints bent too far, sliding feet, lost balance |
| `plan.py` | `new`: makes the job's `PLAN.md`; `check`: PASS only when every shot has a tool, a reason, a second choice, an opened guide and a join; `remind`: points back to the plan |
| `phone/phone.py`, `phone/type_text.py`, `phone/suggest.py` | ADB: find/connect the phone, push media to the gallery, type captions, read app search suggestions |
| `breakdown.py`, `review.py`, `gen_image.py`, `nv_image.py`, `cutout.py`, `render.py` | Gemini shot breakdown and critique (free key first, paid only with `--pay-ok`), AI images (`gen_image.py` is paid), background removal, legacy frame renderer with adaptive motion blur |

## 7. Starting a new video

There are no example projects or templates in this kit, on purpose. Start blank (`npx hyperframes init`, `om new`, `remotion-create`, or plain ffmpeg) and design for this job. Use the registry and shot cards for technique (how to build a globe, a transition, a caption), never for the overall look.

More: `workflow/SOCIAL-POSTING.md`, `workflow/MAKING-SKILLS.md` (how this kit and skills are built and updated), `workflow/reference/` (older lessons, APIs, AI generators).

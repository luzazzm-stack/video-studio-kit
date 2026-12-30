# How we make a video (step by step, any type)

`skills/<name>/…` in these pages = `~/.video-studio-kit/skills/<name>/…`, where setup downloaded it. Only `skills/storycraft` is inside the kit.
Paths: `KIT` = the video-studio-kit folder. `P` = the project folder, e.g. `~/Downloads/<Brand> Videos/<project>`.
Python scripts run as `uv run -q --with <deps> python KIT/scripts/<x>.py …` (deps are listed at the top of each script).
Rule of thumb: after every step that changes what the user will see, **show it and wait for OK**. Steps marked *(optional)* depend on the video type; the type playbook says which.

Pipeline: ask the type → intake → research/assets → script or shot list → a tool for each shot (`PLAN.md`) → voice → music → build → stills OK → test → full render → QA → deliver.

**Come back rule:** long jobs get summarised and the rules get lost. After every summary, at every new step, when a shot changes its tool and when the user complains: read `P/PLAN.md`, then the guide it names (`ROUTER.md` section 6).

---

## 1. Know the video type first (always the first message of a video job)
The prompt already says what the video is: don't show the menu. Ask only what is missing (`workflow/ROUTER.md`). The type sets the questions, rhythm and quality rules, **not the tool**: tools are chosen per shot in step 4b.
It does not: Ask the user what kind of video they want, as a **choice menu**, before anything else. Use the harness's interactive question tool: Claude Code `AskUserQuestion` (options, and the user can type "Other"); opencode its question/ask tool; if neither exists, a numbered list in chat. Let the user pick **one or combine** (for example footage reel + map).

| # | Type | Playbook |
|---|---|---|
| 1 | UI promo (website / app) | `workflow/types/ui-promo.md` |
| 2 | Paid ad (6 / 15 / 30 s, several hooks) | `workflow/types/ad.md` |
| 3 | Footage reel (travel, events) | `workflow/types/footage-reel.md` |
| 4 | Beat-sync / music video | `workflow/types/music-video.md` |
| 5 | Talking head / testimonial | `workflow/types/talking-head.md` |
| 6 | Explainer (motion graphics, data) | `workflow/types/explainer.md` |
| 7 | AI-generated story | `workflow/types/ai-story.md` |
| 8 | Map, route or map stack | `workflow/types/map-route.md` |
| 9 | Slideshow / photo video | `workflow/types/slideshow-photo.md` |
| 10 | Replica of a reference video | `workflow/types/replica.md` |
| 11 | Captions / subtitles | `workflow/types/captions-subtitles.md` |
| 12 | 3D (product, object, logo, room) | `workflow/types/3d.md` |
| 13 | 2D cartoon, anime, stick figure, paper | `workflow/types/cartoon-2d.md` |
| 14 | Abstract, loop, visualizer | `workflow/types/abstract.md` |
| 15 | Screen demo / tutorial | `workflow/types/screen-demo.md` |
| 16 | **Other: describe your own idea** | `workflow/types/custom.md` |

If the user already said what they want, confirm the type in one line instead of asking the whole menu. Then **open the chosen playbook(s)** and ask its intake questions (short, only what is missing). Never fill gaps from old notes.

## 2. Intake (generic questions, add the playbook's own)
- Subject, goal and the one action or feeling wanted; platform; length (default under 60 s, 9:16); audience.
- Voice: first offer the saved voices in `~/.video-studio-kit/voices/` (if there are any); none / male / female *(optional)*. Default man = edge-tts `en-GB-RyanNeural` (UK) / `en-US-AndrewNeural` (US); woman = Kokoro `af_heart`.
- References: watch them first (step 3). Footage or photos: ask which folders; never pick folders yourself.
- Music: the user picks (step 6), or none.
- Computer: everything is made on this one. Only if the user names another machine, or `~/.video-studio-kit/PERSONAL.md` lists faster ones that answer right now, use that; if it does not answer, say so in one line and work here.

## 3. Research and assets (evidence, not memory)
- Facts: read the live page or the user's documents and keep only what they say (prices, years, ratings, features). Write them down with the source.
- Look *(web/app subjects)*: `node KIT/scripts/site_style.js <url>` → real colours, fonts, logo.
- Screens *(web/app subjects)*: `node KIT/scripts/site_shots.js <url> P/shots --paths "pricing|plan" --sections "What travellers say|Why book"`. Mobile shots are 1075×2430; fixed popups are removed.
- Footage and photos: inventory first (resolution, sharpness, noise, watermarks), then the idea. Sharp originals only: short side at least 1080, no upscaling beyond about 1.2×. Frames from a video: `ffmpeg -ss 31 -i hero.mp4 -frames:v 1 -q:v 1 f31.jpg`; contact sheet: `ffmpeg -i hero.mp4 -vf "fps=1/2,scale=240:-2,tile=9x6" -frames:v 1 sheet.jpg`.
- References: a link or a file with speech: `crv "<url>" -o ref --grid --why "..."` (pictures at scene changes + transcript; it can miss text cards and the last screen, so also make a sheet with `sheet.py video`). Local file without speech: `python KIT/scripts/sheet.py video ref.mp4 ref_sheet.jpg --fps 1`. LOOK at the pictures and write down shot lengths, moves and what the first 3 seconds do.
- Generated assets *(optional)*: `scripts/gen_image.py`, `scripts/nv_image.py`, `scripts/cutout.py`; AI video: `workflow/reference/generators.md` (paid or credit-based: say the cost, get a yes).

## 4. Script or shot list (user OK before anything else)
Craft rules for cuts, sound and framing: `workflow/CRAFT.md`. Use `skills/storycraft/SKILL.md` (concept → structure with timings → mode: voice, captions or silent → visual plan). Write a table: `# | Voice line (if any) | On screen (what happens, cut on the beat)`. The playbook gives the beat template for its type. Silent videos still get a shot list. Everything shown must pass the mute test. Then the **script check** (`workflow/REVIEW.md` section 1: swap test, first line, why send it) before the user sees it.

**Energy curve first** (from huashu-motion, measured on 21 launch films: `skills/huashu-motion/references/rhythm.md`). Before the beat table, pick the route (continuous / montage / hybrid) and write the energy 0–10 per stretch. It must have: a hook inside 3 s, steps you can name (not a slope), a burst at about 30–60 % of the length (5–8 cuts, about one per beat), the hero moment on the strongest musical point, and a resolve. Optional: a 0.5–1.6 s stop before the hero hit. Boring shapes to reject: flat 3–5 with one hit at the end, a build that peaks in the last 2 s, the same energy in every scene. When the look is not fixed yet, show **3 directions as key frames** (`om still page.html --at 0,2.5`) and let the user pick or combine. Make them different ideas, each with its own main object or metaphor, not one idea in three colours.

## 4b. A tool for each shot (user sees it with the shot list)
```
python KIT/scripts/plan.py new P      # writes P/PLAN.md, fill it in
python KIT/scripts/plan.py check P    # PASS before anything is built
```
1. Copy the shots into `PLAN.md` with what the viewer sees, still without tools.
2. Choose the best tool for each shot, a second choice and the layers (`ROUTER.md` sections 2 and 3).
3. Open the guide of every row and write in one line what you take from it. A guide nobody opened does not count.
4. More than one tool: fill in the "Look" part and the joins (`JOINING.md`).
5. Show the user the shots with their tools and the cost in plain words. Change the row whenever a tool changes.

## 5. Voice *(optional)*
```
# lines.txt = one voice line per row (spell URLs out: "example travel dot com")
uv run -q --with soundfile --with numpy python KIT/scripts/tts_edge.py lines.txt P/vo --voice en-GB-RyanNeural --rate +8%   # slower: --rate=-10%
uv run -q --with faster-whisper --with soundfile --with scipy python KIT/scripts/words.py P/vo/vo.wav
```
Read the transcript (catches mispronounced URLs and names). Use the printed **onsets** for slams: they are more exact than Whisper's word times after pauses. For recorded speakers, transcribe instead (see `workflow/types/talking-head.md`).

## 6. Music and sound *(optional; the user's choice)*
```
python KIT/scripts/music_candidates.py P/music --mood uplifting --tag travel          # list
python KIT/scripts/music_candidates.py P/music --pick "Happy Times,Just Keep Walking,Mountains" --window 31
python KIT/scripts/beatgrid.py P/music/track.mp3 P/music/grid.json --window 30        # tempo, drops, best window
uv run -q --with numpy --with soundfile --with scipy --with pyloudnorm python KIT/scripts/mix.py \
   --music P/music/happy-times-158.mp3 --start 7.57 --vo P/vo/vo.wav --segments P/vo/vo_segments.json --dur 30.6 --cues P/cues.json --out P/mix_happy.wav
```
**Fit the track on its own bars** (huashu-motion `om beats`): `om beats P/music/track.mp3 --bars --plot P/music/beats.png` gives bar lines, sections (energy), the lift, and the bars where the music can really end. Start the cut on a bar line inside a stable section, keep the track's own ending (a "can end" bar), put its lift on the video's burst or hero moment, and never splice across a lift. After mixing, reject a cut that makes a loudness jump of more than 6 dB that is not in the original.
**Original music (optional 4th option):** huashu-motion composes a score and plays it with real piano, strings and drum samples, free and copyright-safe (`om sound` in an om project; see `skills/huashu-motion/references/music.md`). Say it is composed, not a real track, when you offer it.
Offer 3 previews (with the voice if there is one). If the user supplies the track, use it, and verify its licence for paid use. SFX: `skills/sound-effects/SKILL.md`, `scripts/sfxmix.py`. **Loudness, one rule for the whole kit:** −14 LUFS for social media; mix with peaks at −1.5 dBFS, because making the mp4 adds a little, and the finished file must stay at or below −1. The sound-effects skill says −16 and −4: use our numbers. A quiet film (night, fear, a whisper) is **not** pushed up to −14: mix it at −18 to −20 and check with `qa.py --lufs -18`.

## 7. Build: each shot with its own tool
Take the tool from `PLAN.md`; this table says how to start it. The last program (HyperFrames, Remotion or ffmpeg) only **joins** the shots, it does not have to draw them. Finished shots go in `P/shots/` as `01-name.mp4` (or PNG/ProRes 4444 with see-through background), all in one size, frame rate and colour (bt709).
| Situation | Engine |
|---|---|
| Up to 60 s of designed graphics, UI, text, maps | **HyperFrames** (`skills/hyperframes/SKILL.md`, CLI `skills/hyperframes-cli/SKILL.md`) |
| Over 60 s | **Remotion** (`skills/remotion-create/SKILL.md`, `skills/remotion-markup/SKILL.md`, `skills/remotion-render/SKILL.md`) |
| Several raw takes with people talking (vlog, trek, interview) | **video-use** (`skills/video-use/SKILL.md`) with `scripts/transcribe_local.py` |
| A talking cartoon or anime character | **2d-animation** (`skills/2d-animation/SKILL.md`) |
| A stick figure or whiteboard film, many in one style | `skills/directing-stickman-videos` (limits in `workflow/TOOLS.md`) |
| Words and ink lead the film (launch, kinetic type) | `skills/cinetic-studio` (limits in `workflow/TOOLS.md`) |
| Real 3D objects and rooms | **Blender** (`workflow/TOOLS.md`) |
| Pure footage cuts, speed, captions, overlays, audio | **ffmpeg only** (plain `ffmpeg`; `skills/ffmpeg-skill/SKILL.md` for hints) |
| Launch / product films where the user wants to **click on the frame to change it** | **huashu-motion** (`om`, `skills/huashu-motion/SKILL.md`): `om new P/om` (blank), build, then `om studio P/om` opens the editor (user clicks a spot and writes the change; titles, numbers, colours become input boxes) and you run `om inbox P/om --wait` → `om look <id>` → change only that spot → `om done <id> --note "…"`. Render: `om render P/om --format mp4`. It writes a small "Made with huashu-motion" into the last 1.2 s: put `data-om-signature="off"` on `<html>` unless the user wants it |
| Shots that cannot be filmed or drawn in code | **AI video tools** (`skills/ai-video-director/SKILL.md`, `workflow/reference/generators.md`), then edit with one of the above |
Joining them so they look like one film: `workflow/JOINING.md`. One render at a time on a weak laptop.

HyperFrames build notes:
- Start every project blank with `npx hyperframes init` in `P/hf`: `index.html` (root, sets duration + audio), `compositions/film.html` (all scenes), `assets/`. Set `data-duration` in index.html and `const DUR` in film.html to the same value.
- Composition pattern: every element absolutely positioned; one function `render(t)` sets every element's state from time `t` (pure, deterministic, no CSS animations); a single GSAP timeline drives `render` through a `modifiers` callback. Put a BEAT SHEET comment at the top (each line's onsets) and time everything to it.
- Before hand-building a visual (map, globe, chart, transition), search the registry: `npx hyperframes catalog globe`.
- Check: `npx --yes hyperframes check` (fix errors; safe-zone and line_unread warnings matter: hold the last line at least 2 s).
- Inline data (e.g. globe dots) into film.html; an external `<script src>` inside a `<template>` may not load.
- Motion: `skills/motion-doctrine/SKILL.md` first, then `skills/cut-the-curve/SKILL.md`, `skills/seam-craft/SKILL.md`, `skills/gsap/SKILL.md`.

## 8. Stills / storyboard (user OK before rendering)
```
cd P/hf && npx --yes hyperframes snapshot --at 1.3,2.6,4.4,5.95,7,9.2,10.9,13,15.2,17.6,21.8,25.2,28.6 --no-end -o ../stills_v1
python KIT/scripts/sheet.py stills P/stills_v1 P/stills_v1.jpg
python KIT/scripts/sheet.py compare P/stills_v1 REF.mp4 P/compare.jpg --times 1.4,6.2,7.6,9,12,14.9   # vs the reference (if there is one)
```
Footage-only and AI videos: the storyboard is a contact sheet of the chosen frames or generated stills (`scripts/sheet.py video`). Look at every frame yourself first: clipped text, overlaps, empty space, wrong crops, elements that should be hidden (hide containers with `display:none`). Then open the sheet on the user's screen (`start "" file.jpg` / `open file.jpg`) and explain each frame in one line. Before the user sees it, a fresh reviewer reads the sheet **without the words** (`workflow/REVIEW.md` section 2A). Style doubts → 4–5 variants of key frames.

## 9. Short test with sound
Make a 5–7 s test (or one hook / one segment) with the real sound. For HyperFrames: temporarily set `index.html` to 6.6 s (copy to `index_full.html`, edit `data-duration`), render, restore. Mux each music preview and join them so the user hears all in one clip:
```
npx --yes hyperframes render --quality standard -o ../test6_raw.mp4
ffmpeg -i test6_raw.mp4 -i mix_happy.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest t_happy.mp4   # per track
ffmpeg -f concat -safe 0 -i list.txt -c copy test6_ALL3_music.mp4
```
For a batch (several hooks, several videos): make ONE finished sample, get the OK, then the rest.

## 10. Full render
Only when the user says go. Put the chosen mix in `assets/mix.wav`, then `npx --yes hyperframes render --quality standard -o ../final.mp4` as a background job with a watcher that wakes you when it ends (never ask the user to say "check"). Timing: 30 s ≈ 16 min on a 4-core laptop; render is CPU-bound, so a stronger machine helps more than a GPU. Render on the machine the user named. Stop on the first failed render, keep stderr, and check the new file's duration before overwriting a delivered file.

## 11. QA
`python KIT/scripts/plan.py check P` first (a tool changed on the way?), then every join as 5 frames before and 5 after (`JOINING.md` section 5).
**The strict check:** `uv run -q --with numpy python KIT/scripts/qa.py final.mp4 --size 1080x1920 --dur 30 --script script.txt`. It finds black, frozen and empty pictures, one-frame faults, flashes, wrong loudness, cut-off sound, clicks, holes, missing colour tags, and compares the spoken words with the script. FAIL: fix it, or accept it with a reason (`--allow ending="loops"`). LOOK: look there. NOT MEASURED never counts as good. It also writes the frame sheet.
**The fresh reviewer** (`workflow/REVIEW.md` section 2B): a new helper that knows nothing about the film. Its NO counts.
People in the film: `blender -b file.blend -P KIT/scripts/pose_check.py` and `workflow/types/people.md`.
**Motion QA** (huashu-motion, works on any render): `om qa final.mp4 --sheet 4` lists single-frame pops, every stretch of 1 s or more with no motion, the hard cuts and the motion per second, and tiles the film at 4 frames a second. Fix every pop and every dead stretch after the hook. Graphics and text films: something moves every half second. **Not for held acting:** a scared or listening face may stay almost still, breath and eyes are enough; on the sheets, look for neighbouring tiles that are the same picture (dead) and scenes with the same layout (slideshow).
**Listen** (you cannot hear, this can): `earshot timeline final.mp4` and `earshot critique final.mp4`: check that hits sit on the cuts, the voice is there, nothing sounds wrong; then ask the user to listen once.
Nothing cut off, safe zones respected. Run the storycraft QA list (`skills/storycraft/SKILL.md`, section g) on the finished cut. Open the video on the user's screen.

## 12. Deliver
- Files in `~/Downloads/<Brand> Videos/<project>/`: final mp4, stills sheet, script + captions text (and the SRT if captions were made).
- Tell the user: what changed, file paths, anything derived or unverified.

## 13. Cover, caption SEO, posting *(optional; only for social posts)*
- Cover: design it fresh from this video's own look, 3-4 different ideas as 1080x1920 pages or key frames. Show them on one sheet; the user picks. All important content goes inside y 285–1635 (the Instagram 4:5 grid crop).
- Captions and posting: follow `workflow/SOCIAL-POSTING.md` (real autocomplete phrases, 5 hashtags, an OK, then post from the phone with the chosen cover). Send a short phone/desktop notification when done.

## huashu-motion's `om` command (optional; setup downloads only its guide pages)
`git clone https://github.com/alchaincyf/huashu-motion ~/.local/huashu-motion`, `npm install` there, make the `om` command point to its CLI, then `om doctor` (MIT). Windows with a new Chrome: set `OM_CHROME` to Playwright's `chrome-headless-shell.exe`; if it still does not start, its `cli/lib/cdp.js` and `capture.js` must use the websocket transport. Without it: build with HyperFrames.

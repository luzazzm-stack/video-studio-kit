<div align="center">

<img src="docs/images/logo.svg" width="112" alt="Video Studio Kit logo: a play button built from three pieces">

# Video Studio Kit

**One prompt. Any kind of video.**<br>
A kit for Claude Code and opencode that picks the right tool for every shot<br>
and runs the whole job, from the idea to the finished file.

[![Check](https://github.com/luzazzm-stack/video-studio-kit/actions/workflows/check.yml/badge.svg)](https://github.com/luzazzm-stack/video-studio-kit/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2F6BFF)](LICENSE)
![Claude Code and opencode](https://img.shields.io/badge/works%20in-Claude%20Code%20%7C%20opencode-FF4B33)
![Windows, macOS, Linux](https://img.shields.io/badge/runs%20on-Windows%20%7C%20macOS%20%7C%20Linux-FFB400)

[Install](#install) · [What it makes](#what-it-makes) · [AI video models](#ai-video-models) · [What's inside](#whats-inside) · [What was tested](#what-was-tested)

</div>

<br>

<table>
<tr>
<td width="33%"><img src="docs/images/3d.webp" alt="Three glossy blocks fly in and form a play button"><br><sub><b>3D</b><br>Blender, all from code</sub></td>
<td width="33%"><img src="docs/images/mapstack.webp" alt="The Matterhorn builds up from height layers"><br><sub><b>Map stack</b><br>real height data of the Matterhorn</sub></td>
<td width="33%"><img src="docs/images/ai-local.webp" alt="Flight toward a lighthouse at sunset with crashing waves"><br><sub><b>AI video, on your own computer</b><br>LTX on a Mac mini, 64 s, free</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/images/paper.webp" alt="A paper boat on paper waves"><br><sub><b>2D paper world</b><br>code only, perfect loop</sub></td>
<td width="33%"><img src="docs/images/data.webp" alt="30 Earths line up between the Earth and the Moon"><br><sub><b>Explainer</b><br>30 Earths to the Moon, true to scale</sub></td>
<td width="33%"><img src="docs/images/abstract.webp" alt="Flowing glossy colour shapes"><br><sub><b>Abstract</b><br>a shader, perfect loop</sub></td>
</tr>
</table>

<div align="center"><sub>All made with this kit for this page. No stock footage, no templates. Height data: Terrain Tiles on AWS.</sub></div>

<br>

## Why

There are hundreds of video tools and skills. Each does one thing. You have to find them, install them, learn which one fits, and then glue the results together.

This kit does that part. You say what you want. It reads the prompt, chooses the method for each shot, installs what is missing, makes the parts and joins them into one video. You approve the look before anything long is rendered.

```mermaid
flowchart LR
    P([Your prompt]) --> R{Router}
    R -->|graphics, text, UI, charts| H[HyperFrames<br>Remotion]
    R -->|objects, light, camera| B[Blender<br>three.js]
    R -->|characters, paper, line| D[2D animation<br>SVG]
    R -->|places, routes, layers| M[Real map and<br>height data]
    R -->|looks filmed| A[AI video:<br>installed, hosted<br>or website]
    R -->|your own clips| F[video-use<br>ffmpeg]
    H & B & D & M & A & F --> J[One edit]
    S[Voice, music,<br>sound effects] --> J
    J --> Q[Check frames,<br>loudness, sync] --> V([Finished video])
```

## What it makes

| You want | How the kit makes it |
|---|---|
| **3D**: products, objects, logos, rooms | Blender without its window, or three.js |
| **2D**: cartoon, anime, stick figure, paper, line drawing | drawn poses moved by code with lip sync, or SVG |
| **Abstract**: loops, backgrounds, visualizers | shaders, particles, perfect loops |
| **Maps**: routes, terrain, globes, layered map stacks | real height and route data |
| **AI video**: shots nobody can film | any model you have, see below |
| **Motion graphics**: explainers, charts, data stories | HyperFrames, Remotion |
| **Website and app promos, ads** | your real screens, colours and fonts |
| **Tutorials and screen demos** | your recording, cut and zoomed to the action |
| **Music videos, lyric videos** | cut on the measured beat |
| **Talking head, interviews, testimonials** | cut by the words, captions, clean sound |
| **Footage reels, photo slideshows** | your clips and photos |
| **"Make it like this video"** | the reference is measured shot by shot |
| **Captions and subtitles** | offline transcript, any style |
| **Something else, or a mix** | the router combines methods |

Try:

```
/video a 10 second 3D shot of a glass perfume bottle that builds itself, for Instagram
/video explain how vaccines work as a paper cut-out film, 45 s, calm woman's voice
/video our hike as a layered map that builds up, then cut to these clips
/video a seamless abstract loop for a stage screen, dark blue and orange
```

## Install

Paste this into Claude Code or opencode:

```
Install the video kit from https://github.com/luzazzm-stack/video-studio-kit
Follow INSTALL-PROMPT.md in that repo, step by step.
```

Or do it yourself:

**Windows** (PowerShell)
```powershell
git clone https://github.com/luzazzm-stack/video-studio-kit "$HOME\video-studio-kit"
powershell -ExecutionPolicy Bypass -File "$HOME\video-studio-kit\setup\install.ps1"
```

**macOS / Linux**
```bash
git clone https://github.com/luzazzm-stack/video-studio-kit ~/video-studio-kit
bash ~/video-studio-kit/setup/install.sh
```

Restart your agent and type `/video`. The first install downloads a few gigabytes (voices, speech and listening models). Running it again is safe: it only adds what is missing.

- **Blender for 3D:** `python setup/tools.py --blender`
- **Something doesn't work:** `python setup/doctor.py` shows what is missing and how to fix it.
- **Newest versions of everything:** `git pull`, then `python setup/skills.py` and `python setup/tools.py --update`

## AI video models

One command for all of them. The kit shows what works on your computer:

```
python scripts/gen_video.py --ways
```

| Way | Models | Cost |
|---|---|---|
| **Installed on your computer** | anything ComfyUI runs. Ready to use: Wan 2.2, LTX, HunyuanVideo 1.5, MiniMax H3. Your own workflow file works too | free, private |
| **Hosted, by API** | about 35 with one OpenRouter key (Veo, Seedance, Wan, Hailuo, Runway, Grok, FLUX Video...), Google's Gemini Omni with a Gemini key, all of fal.ai (also Kling) | paid per clip |
| **Websites, in your browser** | Google Flow, Kling, Hailuo and others with free daily credits. You log in, the agent does the rest | free credits |

```
python scripts/gen_video.py --models                                  # models and the price of one clip
python scripts/gen_video.py shot.mp4 "a paper boat in the rain, slow push-in" --via comfy
python scripts/gen_video.py shot.mp4 "..." --model google/veo-3.1-lite --image first.jpg --pay-ok 0.50
```

**It never spends money by itself.** A paid clip shows its price and stops. It starts only with `--pay-ok`, after you said yes.

## What's inside

### Skills it brings

Not copied into this repo. Setup downloads the newest version of each one from its author, 27 skills in all.

| Skill | Job | From |
|---|---|---|
| hyperframes, -cli, -registry, media-use, slideshow, motion-doctrine, cut-the-curve, seam-craft | motion graphics from HTML, about 450 ready effects, media, seamless cuts | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| remotion-best-practices, -create, -markup, -captions, -render | long videos in React | [remotion-dev/skills](https://github.com/remotion-dev/skills) |
| gsap | animation engine | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) |
| video-use | raw takes to a finished cut | [browser-use/video-use](https://github.com/browser-use/video-use) |
| 2d-animation | talking cartoon characters | [sanskarprajapati/claude-2D-animation](https://github.com/sanskarprajapati/claude-2D-animation) |
| ai-video-director | prompts for AI video | [smixs/visual-skills](https://github.com/smixs/visual-skills) |
| sound-effects | choose and place sounds | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) |
| ffmpeg-skill | common edits in one command | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) |
| huashu-motion | rhythm rules, click a frame to change it | [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion) |
| video-shotcraft | 100+ shot recipes | [vincentwei1021/video-shotcraft](https://github.com/vincentwei1021/video-shotcraft) |
| cinetic-studio | launch films and kinetic type | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) |
| capcut-edit | change an existing CapCut project by command | [renezander030/capcut-cli](https://github.com/renezander030/capcut-cli) |
| claude-animation | storybook films drawn fully in code | [buildwithhanif/claude-animation-skill](https://github.com/buildwithhanif/claude-animation-skill) |
| mesh-avatar-studio | one drawing as a blinking, talking avatar | [shinshin86/mesh-avatar-studio](https://github.com/shinshin86/mesh-avatar-studio) |
| directing-stickman-videos | stick figure and whiteboard films | [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) |
| voicestudio | dubbing and dictation app (own models, check licences) | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) |

Tools: [earshot](https://github.com/Leonxlnx/earshot) (the agent hears the video), [claude-real-video](https://github.com/HUANGCHIHHUNGLeo/claude-real-video) (it watches a reference), Kokoro and Qwen3-TTS (offline voices), Whisper (offline transcript), Blender, ffmpeg. Fetched only when a video needs them: [Sculta](https://github.com/wrong-nebula/sculta) (exact 3D models from text) and [Polyfork](https://github.com/lucas-martinic/polyfork-catalog) (about 5,000 free low-poly props). Optional, never installed by default (each with its limits in [workflow/TOOLS.md](workflow/TOOLS.md)): ChatCut, Claude Animation Base and the website paperanimator.com. Licences: [NOTICE.md](NOTICE.md). Thank you to all of them.

### What we added

- **The router** ([workflow/ROUTER.md](workflow/ROUTER.md)): from any prompt to the right method, and how to mix methods in one film.
- **16 playbooks** ([workflow/types](workflow/types)): for each kind of video, what to ask, the steps, the quality bar and what never to do.
- **One pipeline** ([workflow/WORKFLOW.md](workflow/WORKFLOW.md)): idea, script, voice, music, build, stills, test, render, check, delivery. The same for every kind.
- **storycraft** ([skills/storycraft](skills/storycraft/SKILL.md)): our own playbook for story, shots, editing and AI video, with a 40-point check and its sources.
- **A check that can say no** ([scripts/qa.py](scripts/qa.py), [workflow/REVIEW.md](workflow/REVIEW.md)): it measures faults in the finished film, and a fresh reviewer who knows nothing judges the rest.
- **People and faces** ([workflow/types/people.md](workflow/types/people.md)): eyes, blinks, fear, hands, balance.
- **Craft rules** ([workflow/CRAFT.md](workflow/CRAFT.md)): cutting, sound, framing and filming.
- **One job, one tool** ([workflow/TOOLS.md](workflow/TOOLS.md)): what we use for what, what we tried and left out, and why.
- **29 scripts** ([scripts](scripts)): every AI video model in one command, voices, a free offline transcript, beat grid, sound mix, website capture, quality check and more.
- **Setup** for Windows, macOS and Linux with a health check, and small fixes so the borrowed tools also run on Windows.

## How a job runs

1. **Prompt.** The kit says in three lines how it will make it, and what it costs.
2. **Questions.** Three at most, only what changes the result.
3. **Script or shot list.** You say OK.
4. **Pictures first.** Real frames, or 3 different directions when the look is open. You choose.
5. **Short test with sound.**
6. **Full render,** then a check of frames, loudness and sync.
7. **The file,** and a cover and captions if you want them.

It never copies a past video or a template. Each film gets its own idea and look.

## What was tested

As of 29 December 2026.

| | |
|---|---|
| **Installer** | Windows 11 and macOS (Apple chip), in an empty user folder. Linux: only the skill download and the file check, on GitHub |
| **A weak laptop** (4 cores, 8 GB, no graphics card) | everything except local AI video. A simple 3 s graphics clip takes about 1 min, 30 s of real scenes 15 to 20 min, one small 3D frame 3 to 13 s |
| **Mac mini (Apple chip, 16 GB)** | the graphics clips on this page rendered in 4 to 5 s each, the 3D one in about 4 s per frame |
| **Installed AI video** | ComfyUI with LTX 2B on the same Mac mini: 4 s at 768x448 in 54 to 64 s, from text and from a picture. The bigger models (Wan, HunyuanVideo, MiniMax) come from the Framely catalog and were not run by us |
| **9 tools added 29 Dec** | run by us: Cinetic, capcut-cli (made a draft and a preview, not opened in CapCut), claude-animation, Claude Animation Base, the Mesh Avatar Studio sample (21 poses). Only partly: VoiceStudio (its server from source, one spoken line), Stickman Video Director (its own sample fails its own check). Not run: ChatCut, PaperAnimator. Details: [workflow/TOOLS.md](workflow/TOOLS.md) |
| **Hosted AI video** | model list and prices are live. The calls follow the official docs and passed against a test server; no paid clip was made |

Found a kind of video it can't make? [Send the prompt](https://github.com/luzazzm-stack/video-studio-kit/issues/new/choose).

## Your own things stay yours

Brands, saved voices, keys and rules live in `~/.video-studio-kit` on your computer, never in the repo. A `PERSONAL.md` there is read first and wins over the kit.

## Folders

```
SKILL.md        the map the agent reads
workflow/       router, pipeline, craft rules, tools, 16 playbooks
scripts/        our tools
skills/         storycraft (ours); the others are downloaded to ~/.video-studio-kit/skills
setup/          installers, health check, sources.json (the download links)
commands/       /video and /video-help
```

More: [How to use it](HOW-TO-USE.md) · [Contributing](CONTRIBUTING.md) · [Licences](NOTICE.md)

## Licence

[MIT](LICENSE) for everything in this repo. The tools and skills that setup downloads keep their own licences, listed in [NOTICE.md](NOTICE.md). Remotion is free for one person and small teams; bigger companies need its company licence. Some AI models limit business use: the kit prints the licence before it uses one.

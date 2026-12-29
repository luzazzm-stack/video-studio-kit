# Router: from any prompt to the right way to make it

Use this right after the user says what they want. The menu in `SKILL.md` helps people who don't know yet; a clear prompt skips it.

## 1. Read the prompt for five things
| Look for | Examples | Decides |
|---|---|---|
| **What must be seen** | a real product, a place, a feeling, a person talking, numbers | the method (table 2) |
| **How it should look** | filmed, 3D, drawn, paper, flat graphics, abstract | the method and the style |
| **What exists already** | clips, photos, a website, a recording, a song, data | what is used first: the user's own material always wins over made-up pictures |
| **How long, what shape, where** | 15 s vertical for Reels | the engine (up to 60 s HyperFrames, longer Remotion) |
| **Limits** | no money, private, weak computer, needed today | local, hosted or browser (table 3) |

Something that changes the result is missing: ask it, 3 questions at most. Everything else: choose, say it in one line, go on.

## 2. What must be seen → method
| The picture | Method | Playbook |
|---|---|---|
| Graphics, text, UI, charts, logos in motion | HyperFrames / Remotion | `types/explainer.md`, `types/ui-promo.md`, `types/ad.md` |
| Real 3D objects, products, rooms, camera moves | Blender | `types/3d.md` |
| Simple or stylised 3D that must react to data | three.js inside HyperFrames | `types/3d.md` |
| Cartoon, anime, storytime character, stick figure | 2d-animation | `types/cartoon-2d.md` |
| Paper cut-out, flat 2D worlds, line drawing | SVG in HyperFrames | `types/cartoon-2d.md` |
| Abstract, loops, backgrounds, visualizers, particles | shader or canvas in HyperFrames, or Blender | `types/abstract.md` |
| Places, routes, terrain, globes, layered map stacks | map blocks, three.js with real heights | `types/map-route.md` |
| Looks filmed, but nobody can film it | AI video model | `types/ai-story.md` + `reference/generators.md` |
| The user's own clips | cut with ffmpeg / video-use | `types/footage-reel.md`, `types/talking-head.md` |
| A screen, an app, a how-to | screen recording + zooms | `types/screen-demo.md` |
| Photos only | moves and cuts on the photos | `types/slideshow-photo.md` |
| The beat of a song | beat grid first, then any picture above | `types/music-video.md` |
| "Like this video" | measure it, rebuild it | `types/replica.md` |
| Nothing fits | combine | `types/custom.md` |

**Other ways in, only when the prompt fits** (details and limits: "Alternatives" in `workflow/TOOLS.md`):
- Stick figure or whiteboard film, many in one style: `directing-stickman-videos`.
- Kinetic type or launch film where words lead: `cinetic-studio`.
- Storybook film drawn only in code: `claude-animation`. One drawing as a talking avatar: `mesh-avatar-studio`.
- Frames between two drawings (strong NVIDIA card): ToonCrafter. Layers of one anime picture: See-through.
- An existing CapCut project: `capcut-edit`. A Resolve finish: DaVinci Resolve MCP. A hosted editor with a timeline: ChatCut (account, paid steps need a yes).
- Dubbing into another language: VoiceStudio. Paper look on a photo: paperanimator.com (account, ask before uploading).

**Mixing is normal.** One film can have an AI shot, a 3D object, a map and a chart. Make each part with its own method as a clip (same size, same frame rate, same colours), then join and mix once. Decide the join before building: match shape, colour or movement across the cut.

**Two methods could do it:** take the one that shows the idea best with the least risk, in this order: the user's own material → code → Blender → AI video. AI video is last because it costs money or credits and can't be corrected exactly.

## 3. AI video: local, hosted or browser
Run `python scripts/gen_video.py --ways`. It shows what works on this computer right now.
| Way | Good when | Not when |
|---|---|---|
| **Installed model** (ComfyUI) | free, private, many tries; graphics card with 8 GB or more, or an Apple chip with 16 GB or more | weak laptop |
| **Hosted model** (OpenRouter, Gemini, fal) | best quality, sound, 1080p and more, any computer | no budget. The price is shown first; it starts only after a yes |
| **Website in the browser** (Flow, Kling, Hailuo...) | free daily credits; the user is logged in | many clips, or the user is away |

Test the hardest shot first, alone, in the chosen way. If it fails twice, change the method, not only the prompt.

## 4. Say the plan in three lines, then follow `WORKFLOW.md`
"I'll make it as <method> because <reason>. Parts: <list>. Cost: <free / about $x>. First you see <stills or one test shot>."

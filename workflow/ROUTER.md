# Router: from any prompt to the right tool for every shot

A film is not "a 3D video" or "a code video". It is a list of shots, and **each shot gets the tool that makes that shot look best.** The video type (the menu in `SKILL.md`) only chooses the questions, the rhythm and the quality rules. It never chooses the tool.

## 1. Read the prompt for five things
| Look for | Examples | Decides |
|---|---|---|
| **What must be seen** | a real product, a place, a feeling, a person talking, numbers | the shots |
| **How it should look** | filmed, 3D, drawn, paper, flat graphics, abstract | the look that all shots share |
| **What exists already** | clips, photos, a website, a recording, a song, data | what is used first: the user's own material always wins over made-up pictures |
| **How long, what shape, where** | 15 s vertical for Reels | the program that joins it (up to 60 s HyperFrames, longer Remotion) |
| **Limits** | no money, private, weak computer, needed today | local, hosted or browser (table 4) |

Something that changes the result is missing: ask it, 3 questions at most. Everything else: choose, say it in one line, go on.

## 2. Shots first, tools second
1. Write the script and the shot list **without naming any tool** (`WORKFLOW.md` step 4). Say what the viewer sees.
2. For each shot, find its row in table 3. A shot with two kinds of picture in it gets **layers**: for example a 3D object, a generated background and words made in code.
3. Write a second choice for each shot. The hardest shot is tested first.
4. Put it all in `PLAN.md` (`python scripts/plan.py new P`), open the guide of every row, and write what you take from it. Then `python scripts/plan.py check P`. It must say PASS before anything is built.

**Two tools could do a shot:** take the one that gives the better picture for that shot. Not sure: make one still with each and look. Only when they look equally good: the user's own material, then the free one, then the one that is easier to correct. "I already have this program open" is not a reason. Anything paid still needs a yes first.

**All shots ended up with the same tool:** stop. It can be right (a footage reel, one 3D turn, a pure type film), but then write the reason in `PLAN.md`. Without a real reason go back to 2.

## 3. What must be seen → tool and guide
| The picture | Tool | Guide |
|---|---|---|
| Graphics, text, charts, logos in motion | HyperFrames / Remotion; look in `hyperframes-registry` before drawing it yourself | `types/explainer.md`, `skills/motion-doctrine` |
| An app, a website or a phone screen in use | the real screens (`scripts/site_shots.js`) moved in HyperFrames; the phone or laptop around it can be 3D | `types/ui-promo.md`, `skills/hyperframes-registry` |
| Real 3D objects, products, rooms, camera moves | Blender | `types/3d.md` |
| A person or creature that looks, feels, reaches, walks | the tool of its row, plus the acting rules | `types/people.md` |
| Simple or stylised 3D that must react to data | three.js inside HyperFrames | `types/3d.md` |
| Cartoon, anime, storytime character, stick figure | 2d-animation | `types/cartoon-2d.md` |
| Paper cut-out, flat 2D worlds, line drawing | SVG in HyperFrames | `types/cartoon-2d.md` |
| Abstract, loops, backgrounds, visualizers, particles | shader or canvas in HyperFrames, or Blender | `types/abstract.md` |
| Places, routes, terrain, globes, layered map stacks | map blocks, three.js with real heights | `types/map-route.md` |
| Looks filmed, or people and animals moving naturally, and nobody can film it | AI video model, from an approved first picture | `types/ai-story.md`, `reference/generators.md`, `skills/ai-video-director` |
| A drawn or painted picture, a rich background | AI image, then moved in layers | `reference/generators.md` |
| The user's own clips | cut with ffmpeg / video-use | `types/footage-reel.md`, `types/talking-head.md` |
| A screen, an app, a how-to | screen recording + zooms | `types/screen-demo.md` |
| Photos only | moves and cuts on the photos | `types/slideshow-photo.md` |
| The beat of a song | beat grid first, then any picture above | `types/music-video.md` |
| "Like this video" | measure it, rebuild it | `types/replica.md` |
| Going from one shot to the next | a planned join | `workflow/JOINING.md`, `skills/cut-the-curve`, `skills/seam-craft` |
| Nothing fits | combine | `types/custom.md` |

Known weak spots, so do not force them:
- **Code:** people, animals, anything organic looks like clip art.
- **Blender:** people that must act are slow to make well; many small flat graphics are quicker in code.
- **AI video:** exact text, logos, prices, real products and real places come out wrong; physics can float; every clip is a little different.
- **AI image moved in code:** a still that is only stretched or zoomed is seen as a still after about 2 seconds.

**Other ways in, only when the prompt fits** (details and limits: "Alternatives" in `workflow/TOOLS.md`):
- Stick figure or whiteboard film, many in one style: `directing-stickman-videos`.
- Kinetic type or launch film where words lead: `cinetic-studio`.
- Storybook film drawn only in code: `claude-animation`. One drawing as a talking avatar: `mesh-avatar-studio`.
- An existing CapCut project: `capcut-edit`. A hosted editor with a timeline: ChatCut (account, paid steps need a yes).
- Dubbing into another language: VoiceStudio. Paper look on a photo: paperanimator.com (account, ask before uploading).

## 4. AI video: local, hosted or browser
Run `python scripts/gen_video.py --ways`. It shows what works on this computer right now.
| Way | Good when | Not when |
|---|---|---|
| **Installed model** (ComfyUI) | free, private, many tries; graphics card with 8 GB or more, or an Apple chip with 16 GB or more | weak laptop |
| **Hosted model** (OpenRouter, Gemini, fal) | best quality, sound, 1080p and more, any computer | no budget. The price is shown first; it starts only after a yes |
| **Website in the browser** (Flow, Kling, Hailuo...) | free daily credits; the user is logged in | many clips, or the user is away |

Test the hardest shot first, alone, in the chosen way. If it fails twice, take the shot's second choice, not only a new prompt.

## 5. Say the plan in four lines, then follow `WORKFLOW.md`
"The film: <one sentence>. Shots: <1 with tool A, 2 with tool B, 3 with A over B>, because <reason>. Cost: <free / about $x>. First you see <stills or one test shot>."

## 6. Come back to this page
The kit is not something to read once. Open the right guide again:
| When | Do |
|---|---|
| The chat was summarised (compacted) or a new chat goes on with the job | read `PLAN.md` first, then the guide of the step you are in |
| A shot changes its tool | change its row in `PLAN.md`, open the new guide, run `plan.py check` |
| The user complains | find the complaint below, open the guide **before** changing anything |

| The user says | Open first |
|---|---|
| the cut is hard, it jumps, something appears or disappears like magic | `workflow/JOINING.md`, then `skills/cut-the-curve`, `skills/seam-craft` |
| boring, too long, too fast, I don't understand it, people will skip | `skills/storycraft` (sections a, b, g), then the energy curve in `WORKFLOW.md` step 4 |
| the hook is weak, the script is generic | `REVIEW.md` section 1 (swap test), then `skills/storycraft` section b |
| generic, looks like AI, looks cheap | `ROUTER.md` section 2 (is it the right tool?), then golden rule 0 in `SKILL.md` |
| the screen or phone animation is weak | `types/ui-promo.md`, `skills/hyperframes-registry`, `skills/motion-doctrine` |
| it is a still picture, stretched, nothing moves | change the shot's tool: real motion from AI video, Blender or footage |
| it does not look like the picture I approved | the approved still next to the new frame (`scripts/sheet.py compare`), fix the biggest difference first |
| the face or eyes look wrong, no feeling in it | `types/people.md`, one still first |
| "did you even look at it yourself?" | `REVIEW.md` section 2, a new fresh reviewer |
| moves like a puppet, joints look wrong, floats, wrong physics | `types/people.md`, `types/3d.md` or `types/cartoon-2d.md`; if it fails twice, the second choice |
| lips do not match, the voice is noisy, the sound is wrong | `workflow/CRAFT.md` (sound), `scripts/words.py`, `earshot critique` |

The same complaint a second time means the method is wrong, not the setting: say so, and offer the second choice.

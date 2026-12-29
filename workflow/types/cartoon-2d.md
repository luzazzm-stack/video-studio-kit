# 2D: cartoon, anime, stick figure, paper, line drawing

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## Choose the way
| Look | Way |
|---|---|
| A drawn **character that talks and acts** (storytime, anime, stick figure) | `skills/2d-animation/SKILL.md`: an image tool draws the poses from one reference picture, code moves them, lip sync from the voice |
| **Paper cut-out or flat world** (hills, sea, city, objects, simple animals) | SVG layers in HyperFrames, all code, free |
| **Line drawing that draws itself**, whiteboard, diagrams | SVG paths in HyperFrames (`stroke-dashoffset`), free |
| Painterly or full anime motion | AI video from one approved drawing (`workflow/reference/generators.md`) |
| **Stick figure or whiteboard film**, many in one style | `skills/directing-stickman-videos`: it has ready styles, so pick a look and make an original film (not a copy). Limits: `workflow/TOOLS.md` |
| **Storybook drawn fully in code** (no image tool) | `skills/claude-animation`; a painted look with one mascot: Claude Animation Base. Both look simpler than an artist's drawing |
| **One drawing that blinks and talks** as a reusable avatar | `skills/mesh-avatar-studio` |
| Frames between two drawings; layers of one anime picture | ToonCrafter; See-through. Both need a strong NVIDIA card, not tested by us |
| A quick paper cut-out on a photo | paperanimator.com in the browser (account; ask before uploading) |

## Intake (ask, short)
- Who is the character, what do they want in this clip, what goes wrong? One small story is enough for 15 s.
- Style by reference: a picture or a named look. Outline or none, how many colours, texture.
- Voice (whose, language), or only sound? Length and aspect.

## A character that talks
1. **One lead picture** of the character, approved by the user, before anything else. It is the reference for every other drawing.
2. Script with one action per line. Voice first: the voice sets the timing.
3. List the drawings: about 30-45 for 15 s (poses, 4-6 mouth shapes, blink, background, props).
4. Contact sheet of all drawings: same face, same line, same colours. Redraw the odd ones.
5. Move with the 2d-animation scripts. Hold poses, then move fast: 12 drawings per second looks drawn, 24 smooth steps looks like a cheap puppet.

## A paper or flat world
1. 4-7 layers from far to near, each darker or stronger in colour than the one behind.
2. A soft shadow under every layer. That shadow alone makes it paper.
3. Each layer moves at its own speed; near layers move more. One main object has its own weight: it lags, tilts and settles.
4. Light paper grain over everything, 15-25 %.
5. For a loop use only full sine cycles, so the last frame meets the first.

## Quality bar
- The story can be followed without sound.
- The main object is the clearest shape in every frame (squint test).
- Lines, corners and shadows are the same everywhere.

## Rejected / never do
- Complex people built from code shapes: they look like clip art. Let an image tool draw them.
- A famous cartoon character or an artist's name as the style.
- Every part moving all the time.

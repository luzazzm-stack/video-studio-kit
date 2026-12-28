# Abstract, loops, backgrounds, visualizers

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
The feeling is the subject: a background for a talk or a stage screen, a music visualizer, an album loop, an opener, a texture under text, a brand in motion.

## Intake (ask, short)
- Three words for the feeling (heavy, warm, nervous...). Where will it play, and does text sit on top?
- Colours (3-5). Loop or a beginning and an end? With a song: which part?

## Pick one rule, then push it
One simple rule, repeated and varied, looks designed. Five effects together look like a screensaver.
| Rule | Make it with |
|---|---|
| Flowing height field, contour bands, liquid | fragment shader (noise bent by noise) |
| Many small things obeying a force | canvas particles, positions computed from time |
| Grid that a wave runs through | instanced shapes in three.js, or SVG |
| Growth, folding, cutting | SVG paths, or Blender geometry |
| Real light on unreal shapes | Blender, short loops |
| Photos or clips turned into pattern | `npx hyperframes media-treatment`, ffmpeg filters |

Starting points when the user has no idea yet (each is one rule): endless zoom, ink in water, kaleidoscope, aurora, folded paper, ribbons, magnetic dots that follow a point, height lines of a map, stained glass, brush strokes, chalk lines, light through fog.

## Steps
1. Three key frames with three different rules, not three colours of one rule. The user picks.
2. Everything is a function of time: no random without a seed, no "previous frame". Otherwise the render flickers.
3. **Perfect loop:** let time run in a circle (`cos` and `sin` of the same angle feed the noise). First and last frame are then equal. Check: compare both frames.
4. **To music:** `scripts/beatgrid.py` first. Kick moves size, voice moves brightness, big change on the drop. At most two things follow the sound.
5. Text on top: keep a calm, darker or lighter zone where it sits.

## Quality bar
- Looks intended when paused at any frame.
- Slow movement and fast accents, not one constant speed.
- No visible banding: add light grain, export with crf 16-18.

## Rejected / never do
- Purple-blue glow, floating glass balls, lens flares, stars flying past.
- Loop with a visible jump.

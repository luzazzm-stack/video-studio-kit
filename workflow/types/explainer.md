# Explainer (motion graphics, how it works, data and charts)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A video that makes one idea or one set of numbers clear: how something works, a process, a tutorial, a data story. 30–90 s usually. **Up to 60 s: HyperFrames. Over 60 s: Remotion.**

## Intake (ask, short)
- The one thing the viewer must understand or do at the end (one sentence).
- Audience (cold or expert), platform, length, aspect.
- Voice: none / male / female; captions; music.
- Source material: documents, a URL, data files. Every fact and number must come from there.
- Brand colours and font; references to match.

## Structure (60 s; scale)
| s | Beat |
|---|---|
| 0–3 | Hook: the question or the surprising result, visual change by 1 s |
| 3–10 | Ground it: a person, place or situation the viewer knows, and the question they would ask |
| 10–45 | The explanation: ONE concrete example worked through; a diagram that grows one part per beat, each appearing when it is named |
| 45–55 | The payoff: answer the hook, show the number or result large |
| 55–60 | One-line takeaway + call to action in the caption |
Use storycraft's BUT/THEREFORE links between beats; a list of facts joined by "and" fails (`skills/storycraft/SKILL.md`).

## Technique
- The object is the explanation: build a thing whose working is the idea, not a list of bullet cards. See `skills/hyperframes/references/types/explainer.md`.
- Numbers: one at a time, the biggest thing on screen, tabular figures, count-up 1.2–1.6 s then hold, small source line, one data module drives every figure. See `skills/hyperframes/references/types/data.md`. Charts draw in reading order (frame, axis, reference line, data, one annotation); highlight one series.
- Voice: `scripts/tts_edge.py` or `scripts/tts_kokoro.py`, then `scripts/words.py` so each visual lands on its spoken word; pace about 150 words per minute.
- Motion: `skills/motion-doctrine/SKILL.md` first, then `skills/cut-the-curve/SKILL.md`; ready charts and maps in `skills/hyperframes-registry/SKILL.md`.
- Over 60 s: `skills/remotion-create/SKILL.md`, `skills/remotion-markup/SKILL.md`, render with `skills/remotion-render/SKILL.md`. Maps: `skills/remotion-best-practices/remotion-maps/REFERENCE.md`.
- Sound: SFX on visible actions (`skills/sound-effects/SKILL.md`); music ducked under the voice.

## Quality bar
- Mute test: the picture alone carries the idea; the voice adds detail.
- Every number traceable to the source; mark derived numbers to the user.
- Text on screen is short (3–7 words per card) and held at least `max(1.0 s, 0.4 s + characters/16)`.
- Stills approved first; then a 6 s test; then the full render.

## Rejected / never do
- Unverified claims or round numbers nobody confirmed ("1,000+ ..." was rejected as unverified).
- Switching the agreed format on your own (for example a facts-listicle instead of the agreed concept): change one thing at a time.
- A finished diagram dropped on screen at once; bullet-card slideshows.
- Rendering the full video before stills and a test are approved.

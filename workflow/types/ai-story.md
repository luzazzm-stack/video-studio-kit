# AI-generated story (clips from image/video generators)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`. Generator options and costs: `workflow/reference/generators.md`, `workflow/reference/apis.md`.

## When to use
A short film or story made mostly of AI-generated shots (image-to-video or text-to-video), often silent or music-only. Also for a few generated B-roll shots inside another video type.

## Intake (ask, short)
- The story in one sentence; who is it for; length (default 60 s silent = about 12 shots of about 5 s); aspect.
- Style: realistic, illustrated, painterly? (Ask; for marketing the user has disliked fantasy and cartoon looks.)
- Mode: silent, music only, captions only, or voice? Silent is first-class, not a fallback.
- Which generator and budget? **Anything paid or credit-based needs a yes first, with the cost stated.**
- Characters, props, places that must stay consistent; references.

## Pipeline (gates marked)
1. Concept: logline, throughline, one striking image, arc shape (`skills/storycraft/SKILL.md`, section a). **GATE: user OK.**
2. Treatment (5–8 sentences) and beat sheet with a seconds budget that sums to the exact length (60 s: hook 0–3, want 3–8, incident 6–9, complications 9–30, midpoint about 30, low point about 41, climax 42–52, payoff 52–60).
3. Lookbook: 3 style frames, a character sheet (front, side, back, a prop close-up), location reference, one hex colour per beat. Same image model for all stills (`python scripts/gen_image.py name "prompt" 9:16`, `python scripts/nv_image.py out.jpg "prompt" 768 1344`).
4. Storyboard: one cheap still per shot on ONE contact sheet in the final aspect. **GATE: show it and wait for OK before spending any video credit.**
5. Animatic: stills on a timeline with planned durations and text cards, silent; fix pacing here.
6. Generate video only for shots that need motion (hand writing, flame, head turn, reveal); at most 40–50% of shots as image-to-video. Smoke-test 2–3 shots in the chosen style first, hardest shot first; log prompt, settings, cost, file; change ONE thing per retry; cap attempts at 2–3 then fix the keyframe.
7. Edit, text, sound, QA (`workflow/WORKFLOW.md` steps from build on).

## Prompt craft
Read `skills/ai-video-director/SKILL.md` (then its `references/dramaturgy.md`, `references/universal-rules.md` and the one model file: `references/veo.md`, `references/kling.md` or `references/seedance.md`).
- The keyframe carries composition, subject, light and style; the prompt describes ONLY motion, camera and timing, in about 50–80 words: one subject action, one camera move, a pace word, one positive consistency rule ("the face and clothing stay identical to the keyframe").
- Paste the same STYLE + PALETTE + CHARACTER + LIGHT block into every prompt. Change one variable between consecutive shots of one character.
- State screen direction in every prompt (travel left to right; a flip is a deliberate beat).
- Positive constraints, not "no/don't". No stacked camera moves; fast spins morph, so build energy in the edit.
- Render text, dates, maps, charts and logos in code, never with the video model.
- Any AI video model: `python scripts/gen_video.py` (first `--ways`, then `--models`; details in `workflow/reference/generators.md`). Test ONE shot and show it before batching.

## Silent storytelling
Carry each story fact with two visible clues and no caption; every shot passes the mute test (one verb + one meaning); show time passing by repetition with change; one recurring motif planted early and paid off in the last 10 s; a 2–3 s still "breath" before the final act. Text cards only for what images cannot carry (a date, a place), at most 2 in 60 s.

## Music and loudness
If "silent" means no audio at all, discard every generated audio track. With music: the user picks it; mix to −14 LUFS for social (the sound-effects skill uses −16; ask which delivery needs), true peak at most −1 dBFS.

## Quality bar
Review at full playback speed (stills hide motion problems); all keyframes on one sheet look like one artist; hands and faces hold; no morphing mid-clip; face drift covered with backs, hands, silhouettes.

## Rejected / never do
- Spending generation credits or paid API calls without an OK.
- Generating video before the stills are approved.
- Presenting generated demo clips as the user's own work or portfolio; label what is generated when it matters.
- Slick equal-length shots; vary 2–6 s and cut on action.
- Re-rolling the same prompt again and again: fix the keyframe.

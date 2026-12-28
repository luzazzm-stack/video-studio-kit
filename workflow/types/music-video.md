# Music video (beat-synced edit, lyric video, visualizer)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
The song is the structure: edits cut to a track, lyric videos, audio visualizers, hype edits. If the track backs a travel or product reel, also read `workflow/types/footage-reel.md` or `workflow/types/ad.md`.

## Intake (ask, short)
- The track (a file from the user, or pick 3 candidates); which part (the drop, the chorus) must be used; length.
- Kind: footage edit, motion-graphics edit, lyric video, visualizer?
- Visual source: which footage or earlier approved graphics to reuse? If the user says "reuse the earlier ads", reuse those; do not build from new footage.
- Lyrics text (lyric video): ask for it; do not trust transcription of music.
- Reference edits to match (watch them as frame sheets, `scripts/sheet.py video`).

## Pacing guide (120 BPM example, 30 s; the real song decides)
| Time | Section | Cut density |
|---|---|---|
| 0–2 s | Hook on bar 1: strongest image, a hit within 0.5 s | one shot |
| 2–12 s | Verse / build | 4 bars per shot when calm, 2 bars in the pre-chorus |
| 12–14 s | Stop-down: 1 beat to 1 bar, held still, near-silence | hold |
| 14–26 s | Drop / chorus | 1 bar per shot, bursts of 4–8 beats at half-bar |
| 26–30 s | Resolve + button | longer shots, a short dry last note |
Find the real sections first: `npx hyperframes audio <track> --only sections,onsets,moments --json` (see `skills/hyperframes/references/types/music.md`) and `python scripts/beatgrid.py track out.json --window 30 --drop-at 14`.

## Technique
- Cut on bars, not every beat. At least 70% of cuts on a downbeat; on the beat or 1–2 frames before it, never after. Change the interval at each section boundary.
- The strongest energy jump gets the biggest visual change (scale jump, colour change, smash cut, hero image) plus an impact SFX. Hold the 1–4 beats before it.
- Lyric video: group words by phrase and land each on its sung word; see `skills/hyperframes/references/captions.md`; align the user's lyrics with `scripts/words.py`.
- Visualizer: `skills/remotion-markup/audio-visualization.md` (Remotion) or blocks from `skills/hyperframes-registry/SKILL.md`.
- Transitions: at most 3 types, each with a job; use `skills/cut-the-curve/SKILL.md` for velocity-matched seams.
- Sound: keep the song clean; add SFX only on visible hits (`skills/sound-effects/SKILL.md`, `scripts/sfxmix.py`); loudness −14 LUFS.
- A decoded copy for analysis: `ffmpeg -i track.m4a -ar 44100 track.wav`.

## Quality bar
- Verify the sync yourself before showing: frames at the beat times, or a waveform next to the cut list. A cut that is right in feeling beats a beat-perfect cut on the wrong image.
- Hold one or two peaks for at least 2 bars; no shot under 0.5 s except one flash run.
- Show ONE finished sample and get an OK before producing the rest of a batch.

## Rejected / never do
- Stock clips; footage that is not what the user said to use.
- Edits that are not beat-synced (a batch of six was rejected on this).
- A reference style copied loosely: watch the reference and compare stills side by side.
- Rendering a whole batch without a single check-in.
- Using a track the user dislikes; the user picks the track.

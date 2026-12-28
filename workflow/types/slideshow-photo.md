# Slideshow / photo video

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A video made from still photos or slides: memories, a gallery, a before/after, a product set, an event recap. Not for a live presentation deck: if the user wants to present live with slides and speaker notes, use `skills/slideshow/SKILL.md` (HyperFrames present mode) instead of rendering a video.

## Intake (ask, short)
- Which photos (folder or list)? Order by story, date, or the user's pick? Never pick folders yourself.
- Length (about 2–3 s per photo, 15–60 s total), aspect, platform.
- Music (the user's choice, beat-synced?), voice, captions per photo?
- Style: calm and elegant, energetic, documentary, brand colours?
- End card, logo, link.

## Structure (30 s, 10 photos; scale)
| s | Beat |
|---|---|
| 0–2 | Best photo first as the hook, already moving |
| 2–24 | One idea per photo, durations varied 1.5–4 s, order that reads as BUT/THEREFORE rather than a list |
| 24–27 | Peak image held (at least 2 bars if on music) |
| 27–30 | Closing image that mirrors the opening + short end card |

## Technique
- **A still must move.** Slow push or pull (Ken Burns), a pan with a different direction per photo, or depth parallax from a cut-out (`python scripts/cutout.py name` then layer speeds). Static photos with fades read as a slideshow.
- Seamless transitions with a job (match cut, whip, zoom-through); at most 3 types (`skills/cut-the-curve/SKILL.md`). Hard cuts on the beat are fine.
- ffmpeg Ken Burns for a quick version: `ffmpeg -loop 1 -i photo.jpg -vf "zoompan=z='min(zoom+0.0008,1.15)':d=75:s=1080x1920:fps=25" -t 3 -pix_fmt yuv420p clip.mp4` (render the photo at 2× first so the zoom stays sharp), then `ffmpeg -f concat` to join. Richer motion and text: HyperFrames (`skills/hyperframes/SKILL.md`).
- Beat sync: `python scripts/beatgrid.py track out.json --window 30`; change photo on bars; vary lengths.
- Photos of different aspect: crop to the main subject, or place on a blurred copy of themselves on purpose; never stretch.
- Captions or dates only when the facts are confirmed; keep inside the safe box (`workflow/types/ad.md`).
- Sound: music from the user, light SFX on the transitions (`skills/sound-effects/SKILL.md`).

## Quality bar
- Every photo sharp: at least 1080 px on the short side, no upscaling beyond about 1.2×; crop at 1:1 pixel scale. Drop soft or blurry photos or tell the user.
- No two neighbours move the same way; no equal-length rhythm throughout.
- Faces are not cropped through the eyes; horizon straight.
- Stills of the first frame and 5 timestamps shown before the full render.

## Rejected / never do
- A "slideshow" look: one-second hard cuts with words, or static photos on fades.
- Low-resolution or stretched photos.
- Picking photos or folders the user did not name.
- Music the user did not choose.

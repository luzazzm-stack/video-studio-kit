# Footage reel (travel, trek, event, behind the scenes)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A reel cut mainly from the user's real video clips (phone or camera), usually beat-synced to music, graded, with light text. Combine with `workflow/types/map-route.md` or `workflow/types/ad.md` when asked.

## Intake (ask, short)
- Which footage folder(s)? **Never pick folders yourself**, and never use a folder the user has called old, mixed or stock.
- Platform and length (default 15–30 s, 9:16); music (the user supplies or picks from previews); voice (default none); captions or text?
- Who or what must be shown (people, places)? Anything the business does not sell that must not appear?
- Brand: logo, end card, link, and when the brand first appears.
- Any clips the user already loves or hates?

## Steps (assets first, idea second)
1. **Inventory before any idea.** Probe every clip and drop weak ones:
   `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 clip.mov`
   Keep short side at least 1080, sharp, low noise, natural grade. Skip 720p/480p (messaging-app compressed), grainy, over-saturated or high-contrast clips, stock-looking clips (numeric stock file names), and clips with burned-in third-party watermarks or channel names.
2. **Contact sheet** of the survivors: `ffmpeg -i clip.mov -vf "fps=1/2,scale=240:-2,tile=9x6" -frames:v 1 sheet.jpg`; look at it. Write a short list of the best shots (file, in/out, what happens).
3. **Idea and shot list** from what exists, using `skills/storycraft/SKILL.md` (hook, one escalation, payoff). Show people on the trail, not only empty postcard views.
4. **Cut to the beat:** `python scripts/beatgrid.py track.mp3 out.json --window 28`. Cut on bars; big changes on phrase starts and the drop; cut on the beat or 1–2 frames before it. Median shot 2–3 s; a visible change at least every 3–4 s.
5. **Vertical from landscape:** use native vertical or 4K sources. A soft 1080p crop blown up to vertical is rejected. Otherwise keep the frame wide and add text or a blurred pad on purpose.
6. **Grade lightly:** natural look. For dull footage use `skills/media-use/SKILL.md` (`references/grading.md`, `npx hyperframes media-treatment`), or ffmpeg colour filters in an ffmpeg-only cut. Never CSS filters in HyperFrames.
7. **Sound:** music from the user; real SFX (whoosh on moves, impact on the hit) via `skills/sound-effects/SKILL.md` or `scripts/sfxmix.py`; mix at −14 LUFS.
8. **Text and end card:** bold sans, inside the safe box (see `workflow/types/ad.md`); keep the end card short.

**Other ways in** (limits: `workflow/TOOLS.md`): an existing CapCut project: `skills/capcut-edit`; a finish in DaVinci Resolve: DaVinci Resolve MCP (Studio edition); a visual AI editor: ChatCut (account, ask before uploading).

## Engine
ffmpeg-only for pure cuts and grade (plain `ffmpeg`; `skills/ffmpeg-skill/SKILL.md` lists request-to-operation hints). HyperFrames (`skills/hyperframes/SKILL.md`) when text, graphics or transitions are layered on the footage. One render at a time on a weak laptop.

## Quality bar
- Every clip passes the inventory rules; the user can name no "soft" shot.
- Cuts land on the beat; check with frames at the beat times (`python scripts/sheet.py video out.mp4 sheet.jpg --fps 2`).
- The music licence is clear (a "no copyright" track from a video site is not proof; verify before paid ads).
- Show ONE preview first; only then variations.

## Rejected / never do
- Stock footage ("generic"); 720p, grainy or over-saturated clips.
- Cuts that are not on the beat, or a reference style copied loosely.
- Activities the business does not sell; empty scenery with no people.
- Picking footage folders without asking; reusing a folder the user excluded.
- Rendering the full video before the user says go; batching variants before one is approved.

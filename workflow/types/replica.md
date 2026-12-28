# Replica (recreate a reference video)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
The user gives a reference video and wants it recreated "exactly", or rebuilt with their own brand, text, footage or numbers. For "in the style of" or "like this but new content", use the reference as a craft bar and follow the matching type playbook instead.

## Intake (ask, short)
- The reference file or link, and how exact: **frame-exact copy**, **same structure with our content**, or **same style, new idea**?
- Whose is the reference? Recreate your own or licensed work as-is; for someone else's work, copy the craft (timing, motion, structure) with the user's own brand, words and media rather than their artwork, music or logos. Ask if unsure.
- What changes (text, logo, colours, footage, numbers, voice) and what must stay identical?
- The assets to use; the delivery spec (same length, fps, aspect as the reference?).

## Steps
1. **Probe and watch:** `ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration,codec_name -of default=nw=1 ref.mp4`; frame sheet: `python scripts/sheet.py video ref.mp4 ref_sheet.jpg --fps 2`, then LOOK at it. Do not describe the reference from a text summary.
2. **Breakdown:** `python scripts/breakdown.py ref.mp4 breakdown.json` (Gemini shot-by-shot JSON: shots, text, type, easing, colours; needs a Gemini key) and check it against the sheet. Find cut times: `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep pts_time`.
3. **Measure:** sample real colours from frames, read fonts from the letter shapes (match the closest font; say which), note the motion curves (push, slam, blur), audio events (hits, whooshes) and their times.
4. **Edit map:** write a table `t_in | t_out | what happens | text | motion | sound`. Show it to the user if anything is ambiguous.
5. **Build** in HyperFrames (`skills/hyperframes/SKILL.md`), timing every element to the table.
6. **Sound:** rebuild with real SFX files at the mapped times (`skills/sound-effects/SKILL.md`, `scripts/sfxmix.py`). Do not chop the reference audio into SFX (it sounds like distorted clicks), and do not mute the original design: re-time the existing SFX through the edit map.
7. **Compare:** stills at the same timestamps side by side: `python scripts/sheet.py compare STILLS_DIR ref.mp4 compare.jpg --times 1.4,6.2,...`.

## Overlay and side-by-side checks
- Side by side: `ffmpeg -i ref.mp4 -i ours.mp4 -filter_complex "[0:v]scale=540:-2[a];[1:v]scale=540:-2[b];[a][b]hstack" cmp.mp4`.
- Difference: `ffmpeg -i ref.mp4 -i ours.mp4 -filter_complex "[0:v][1:v]blend=all_mode=difference,eq=brightness=0.2" diff.mp4` (bright areas are mismatches; scale both to the same size and fps first).
- 50% overlay for position checks: `blend=all_mode=average`.
- Numbers: `-lavfi "[0:v][1:v]ssim"` or `psnr` for a rough match score; a score is a hint, the eyes decide.
- Audio: compare loudness and event times; the same LUFS as the reference unless the user says otherwise.

## Quality bar
- Every shot start/end within 2 frames of the table; text positions match to a few pixels; fonts, colours and easing visibly the same at the checked timestamps.
- Differences the user asked for are the only differences.

## Rejected / never do
- Describing the reference in words and building from the description (it gave generic motion).
- Copying the reference style loosely.
- Muting or replacing the reference's whole sound design instead of re-timing it.
- Using the reference's own audio chops, logos or artwork when they are not the user's.
- Rendering before the side-by-side stills are approved.

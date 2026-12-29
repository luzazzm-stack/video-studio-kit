# Talking head (interview, testimonial, guest review, founder message)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A real person speaking to camera (or voice recorded over scenes), cut tight, with captions and B-roll or cards over it. Usually 30–90 s; over 60 s build with Remotion.

## Intake (ask, short)
- The raw recording(s) and who is speaking; may their words be shortened or reordered? **Default: keep the speaker's own words, in the order spoken; ask before reordering or cutting a thought.**
- Target length and platform; vertical or landscape.
- B-roll: which footage or photos may cover the cuts? (Ask; do not pick folders.)
- Captions: yes/no, language, style; how to spell names and places (use the user's spelling).
- Lower third (name, role)? Logo, end card, link?
- Which machine renders, if the user names one (render there only).

## Structure (about 60 s; scale)
| s | Beat |
|---|---|
| 0–3 | Cold open: the strongest line of the speaker, captioned, already on screen at frame 0 |
| 3–8 | Who is speaking (lower third) + the situation |
| 8–45 | The story in the speaker's words; B-roll over the cuts; one punch-in or card per thought |
| 45–55 | The payoff line |
| 55–60 | Short end card or caption with the link |
A hook can be the speaker's own best line moved to the start only if the user agrees.

## Steps
Several takes, or more than about 2 minutes of raw material: use `skills/video-use/SKILL.md` for steps 1-3 and 5 (transcript with `scripts/transcribe_local.py`). One short clip: the steps below. Framing and caption place: `workflow/CRAFT.md`.
1. **Transcribe and read it.** `npx hyperframes transcribe <file> --json --model small.en` (English; a non-English file needs `--model small --language <code>` or it gets translated) or `python scripts/words.py audio.wav`. Quiet speech can be skipped: re-transcribe gaps as separate short chunks. Remove words inside long silences (hallucinations).
2. **Paper cut:** mark keep/remove in the transcript. Cut by text with `node skills/media-use/scripts/transcript-cut.mjs --input in.mp4 --transcript words.json --remove ...` (see its `--help`), or cut with plain ffmpeg. Cut where a thought ends, never mid-word.
3. **Clean the audio:** `ffmpeg -i in.mp4 -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-14:TP=-1.5" out.mp4` as a start; listen.
4. **B-roll and cards:** cover every jump cut with B-roll or a punch-in, and let the sound overlap the cut (the next sentence starts under the old picture, or the old one ends under the new); cards and lower thirds from `skills/hyperframes/references/overlays.md` (portrait positions listed there).
5. **Captions:** see `workflow/types/captions-subtitles.md`.
6. **Music** (optional) under the voice, ducked about −8 dB (`python scripts/mix.py ...` or `skills/media-use/references/mixing.md`); the voice stays clearly first.

**Other ways in** (limits: `workflow/TOOLS.md`): the same cut inside a visual timeline: ChatCut (its own account; it cleans silences and fillers; the Web version uploads the footage, so ask first and say if a paid step comes). A project the user already has in CapCut: `skills/capcut-edit`. A voice dubbed into another language: VoiceStudio.

## Engine
ffmpeg for cut, captions and overlays on a single clip. HyperFrames for animated cards and B-roll layers. Remotion for over 60 s.
Many graphics offset in one ffmpeg pass can freeze at 0% CPU. Working recipe: pass 1 video only, pad each graphic with `tpad=start_duration=X:color=black@0.0` (format `yuva444p`) instead of `-itsoffset`, chain the overlays with `eof_action=pass`, add `-nostdin`; pass 2 muxes the audio with `-c:v copy` and an `afade`. If the ffmpeg build has no `subtitles` filter (no libass), render the captions as a transparent qtrle `.mov` (`color=black@0` + `subtitles=...:alpha=1`) on a machine that has it, then overlay that. On Git Bash set `MSYS_NO_PATHCONV=1`.

## Quality bar
- Every word in the captions matches what is said; names spelled as the user gave.
- Speech at −14 LUFS, no clipping; the room tone does not jump at cuts (add a 2-frame audio fade).
- Face is never covered by text or cards; captions inside the safe box.
- Cuts hold at least reading time plus 0.5 s; B-roll is sharp and relevant.

## Rejected / never do
- Rendering on a different machine than the one the user named ("render it on machine X" means only there, even if the kit's default is another host).
- Letting a long ffmpeg job sit frozen: check CPU and duration, change the recipe.
- Words put into the speaker's mouth, or reordered without the user's OK.
- Stock B-roll when the user has real footage.

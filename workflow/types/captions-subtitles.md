# Captions and subtitles

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`. Used alone (captions on an existing video) or as a layer in `workflow/types/talking-head.md`, `workflow/types/ad.md`, `workflow/types/footage-reel.md`.

## When to use
Burned-in captions (word-pop or classic), an SRT/VTT file, translated subtitles, lyric text, or captions on a video someone else shot.

## Intake (ask, short)
- The video file; the spoken language; the caption language(s).
- Output: burned in, SRT/VTT file, or both? Platform and aspect.
- Style: classic bottom lines, or animated words (2–3 words at a time, highlight the spoken word)? Brand font and colour?
- Spellings of names, places and brand words (use the user's spelling); words to leave out.
- Is there a script or lyrics text to align instead of transcribing?

## Steps
1. **Transcribe and read it.** `npx hyperframes transcribe in.mp4 --json --model small.en` for English. Other languages need `--model small --language <code>`; otherwise the default model translates into English. Or `python scripts/words.py audio.wav`. Quiet speech can be skipped: re-transcribe the gaps as short chunks. Drop invented words over silence (Whisper adds "Thank you." there). Read the whole transcript; more than 20% nonsense tokens means retry with a larger model or use the user's text.
2. **Fix the text** with the user's spellings. Never two words in one timed entry; match words by position, not text.
3. **Group:** 2–3 words for high energy, 3–5 conversational, 4–6 calm; break at a sentence end, a pause of 150 ms or more, or the word limit. One group on screen at a time; start 0.1–0.3 s in, not at 0.
4. **Burn in or export:**
   - HyperFrames animated captions: `skills/hyperframes/references/captions.md` (ready styles: `npx hyperframes catalog --tag caption-style --json`).
   - Remotion (long videos, over 60 s): `skills/remotion-captions/SKILL.md`, `skills/remotion-best-practices/remotion-captions/transcribe-captions.md`, `.../display-captions.md`, `.../import-srt-captions.md`.
   - ffmpeg classic subtitles: write an SRT, then `ffmpeg -i in.mp4 -vf "subtitles=subs.srt:force_style='Fontname=Inter,Fontsize=18,Outline=2'" -c:a copy out.mp4`. If the build has no `subtitles` filter (no libass), render the captions as a transparent qtrle `.mov` (`color=black@0` + `subtitles=...:alpha=1`) elsewhere and overlay it. On Git Bash set `MSYS_NO_PATHCONV=1`; keep a local fonts folder for `fontsdir`.
   - Toggleable: mux the SRT as a subtitle stream (`-c:s mov_text`) and also deliver the `.srt`.
5. **Check:** frames at 6–8 caption times (`python scripts/sheet.py video out.mp4 sheet.jpg --fps 1`), read them against the audio; `python scripts/qa.py out.mp4`.

**Other ways in** (limits: `workflow/TOOLS.md`): a CapCut project that already exists: `skills/capcut-edit` (`npx -y capcut-cli`, close the project first, give `--drafts` a folder you chose). Subtitles translated or dubbed into another language: VoiceStudio (pick an Apache-2.0 voice model for business). A timeline editor with captions in the browser: ChatCut (account; the Web version uploads the footage, ask first).

## Readability numbers
- Reading speed: at most 20 characters per second for dialogue; real reading is about 3–4 words a second, so do not follow "5–10 words per second" advice. At most 2 lines, 7 s per caption, a gap of at least 2 frames between captions.
- Size at 1080×1920: bold sans-serif, at least 64 px (64–80 body, 100–140 for one-word hits), white with a 6–8 px dark outline or backing.
- Position: inside x 80–940, y 270–1250; bottom 670 px is covered by the app's own text and buttons; not over faces.
- The font must contain the script's characters (Devanagari, Arabic, CJK need a font that has them; Arabic needs shaping: `skills/remotion-markup/arabic-text.md`).

## Quality bar
- Every caption matches what is said; spellings match the user's; no stale caption stays after its speech.
- Contrast holds on bright and dark frames.
- Original audio untouched; loudness at −14 LUFS if re-encoded.

## Rejected / never do
- Every word jumping, growing and changing colour. It pulls the eye off the video. Default: calm lines that appear and stay; move or colour only the one word that matters. Animated words only when the user wants that style.
- Trusting the first transcript unread (mispronounced or translated text, invented words over silence).
- Captions inside the app's button zone or over the speaker's face.
- Burning in a language the user did not ask for.
- A single huge ffmpeg pass with many offset graphics (it froze); render captions as one overlay file instead.

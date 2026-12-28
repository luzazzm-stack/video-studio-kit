# Paid social ad (6 / 15 / 30 s, Meta, TikTok, Shorts)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`. For website/app interface promos use `workflow/types/ui-promo.md`; for footage-led ads combine with `workflow/types/footage-reel.md`.

## When to use
A short ad whose job is a click, a booking or a signup, usually vertical 9:16, usually several cuts and several hooks.

## Intake (ask, short)
- What is sold and the one action wanted (visit, book, install)? What is the proof (rating, award)? Only facts the user confirmed.
- Audience: is it cold (never saw the brand)? A hook that needs brand knowledge fails on a cold audience.
- Lengths wanted (6, 15, 30 s) and how many hook variants (default 3–4, same body).
- Voice: none / male / female; captions (default on, sound-off design); music (the user's choice, or none).
- Look: brand colours, footage or graphics source, references. Any rule about when the brand name or logo appears.
- Price shown or not; legal lines.

## Structure
| Length | Pacing guide |
|---|---|
| 6 s | Hook 0–1.5, one payoff visual, brand + CTA from 4.5 |
| 15 s | Hook 0–3, one problem/turn, payoff 8–12, end card 13–15 |
| 30 s | Hook 0–3, setup 3–8, two turns 8–22 (a re-hook at about 33% and 66%), payoff 22–27, end card 27–30 |
Hook: visual + text + audio together; a visible change by 1 s; the viewer knows the topic or question by 3 s; the first frame is never black, a logo or a title card. Variants swap only the first 3 s (for example a POV line, a question, a striking number, pure visuals) and share the same body. The end card is short (about 2 s) but long enough to read the URL or button.

## Safe zones (1080×1920)
Meta: keep about 14% top (269 px), 35% bottom (672 px) and 6% each side clear of text, logos and key content. Universal box: all text, logos and key content inside x 80–940, y 270–1250; right 140 px reserved for buttons. Bold sans-serif, at least 64 px (100–140 px for one-word hits), white with a dark outline or backing. Check with `npx --yes hyperframes@0.9.72 check` (`outside_safe_zone` warnings).

## Technique
- Seamless transitions beat hard 1-second cuts: whip pan, zoom-through, speed ramp, 1.3–1.6 s shots; see `skills/cut-the-curve/SKILL.md`, `skills/motion-doctrine/SKILL.md`.
- Show people and the experience, not only the product. Only sharp footage.
- SFX on every visible action, audible within about 3–6 dB of the music at hits; mix −14 LUFS, peak −1.5 dBFS (`scripts/mix.py`, `scripts/sfxmix.py`, `skills/sound-effects/SKILL.md`).
- Variants: build the shared body once, render each hook separately, then join with ffmpeg concat; name files `<brand>-ad-<len>s-v<n>-<hook>.mp4`.
- Quality check: `python scripts/qa.py final.mp4` (blank frames, loudness) and read the contact sheet.

## Process
Make ONE hook variant of ONE length, show stills, then the test, get an OK, only then the rest. If a concept is rejected, rebuild from the user's scene plan (describe scenes, storyboard stills, approve, build); do not patch.

## Rejected / never do
- Slideshow feel: 1-second hard cuts with words.
- Generic stock footage; soft, low-resolution mountain or product shots.
- A hook that only makes sense to people who already know the brand.
- Swapping the agreed concept for a different format (native listicle, grey UI skit) without being asked; change one thing at a time.
- Showing the brand before the moment the user chose; long end cards.
- Chasing an AI reviewer's score (it plateaus around 5/10 and rates pro references 6/10); use it to find bugs only.
- Blank frames at transitions, ghosting from too few motion-blur samples, quiet SFX.
- Adding background music or voice the user did not ask for.

# Custom: "Other, describe your own idea" (and combining types)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`. Use this when the user picks "Other" in the type menu, or wants two types in one video.

## 1. Ask 4–6 short questions (one round, use the question tool; offer options plus free text)
1. **Goal:** what should the viewer think, feel or do after watching?
2. **Audience and platform:** who watches, where (Reels/TikTok/Shorts, YouTube, website, event screen)?
3. **Length and aspect:** default 9:16 under 60 s; anything over 60 s is built with Remotion.
4. **Look and references:** brand colours and font, a reference video or two to watch, things the user dislikes.
5. **Voice and music:** none, male, female, user's own recording; music is the user's choice or none.
6. **Media available:** footage, photos, screenshots, logos, data, a script? Which folders (never pick folders yourself)? Anything that must not be used?

Do not assume answers from old notes or other projects. If the user already described the idea, ask only what is missing.

## 2. Map the idea to the nearest playbooks
Read the closest 1–3 playbooks in `workflow/types/` and take the parts that fit:
| The idea contains | Borrow from |
|---|---|
| a real interface or website | `workflow/types/ui-promo.md` |
| the user's own clips | `workflow/types/footage-reel.md` |
| a track driving the cuts | `workflow/types/music-video.md` |
| a person speaking | `workflow/types/talking-head.md` |
| facts, steps, numbers | `workflow/types/explainer.md` |
| a click/booking goal, several hooks | `workflow/types/ad.md` |
| generated shots | `workflow/types/ai-story.md` |
| a place, route, globe | `workflow/types/map-route.md` |
| still photos | `workflow/types/slideshow-photo.md` |
| a reference to copy | `workflow/types/replica.md` |
| on-screen words from speech | `workflow/types/captions-subtitles.md` |
| an object that turns, opens or is built | `workflow/types/3d.md` |
| a drawn character or a paper world | `workflow/types/cartoon-2d.md` |
| a feeling, a background, a pattern | `workflow/types/abstract.md` |
| a screen that teaches something | `workflow/types/screen-demo.md` |
Then pick the craft skills: story and QA `skills/storycraft/SKILL.md`; engine `skills/hyperframes/SKILL.md` (up to 60 s) or `skills/remotion-create/SKILL.md` (over 60 s); media `skills/media-use/SKILL.md`; sound `skills/sound-effects/SKILL.md`; motion `skills/motion-doctrine/SKILL.md`; ready visuals `skills/hyperframes-registry/SKILL.md`; AI shots `skills/ai-video-director/SKILL.md`. If a combined video has several parts (for example a footage reel with a map segment), build each part with its own playbook, then join them (`workflow/JOINING.md`).

## 3. Write a one-page plan and wait for OK
- Logline (one sentence) and the one striking image.
- Structure: a beat table with seconds that sums to the exact length (storycraft's 15/30/60/90 s timings are a guide, not a fixed scene list).
- The tool for each shot and why (`PLAN.md`, see `workflow/ROUTER.md`), and what joins them.
- Assets: what exists, what must be made or fetched, what the user must still send.
- Sound plan: voice/music/SFX/silence.
- Risks and anything unverified or paid (credits, API cost).
Show it; **no building before the user says OK.**

## 4. Run the universal pipeline
Follow `workflow/WORKFLOW.md` from "script or shot list" on: stills or storyboard OK, short test, full render only on the user's go, QA, delivery.

## 5. Teach the kit (after an approved result)
Offer once: "Want me to save this method as a new playbook?" If yes: write `workflow/types/<name>.md` in the same format as the others (when to use, intake, structure with timings, tools with exact paths, quality bar, rejected/never do) and add a row to the table in `SKILL.md` and to the menu in `workflow/WORKFLOW.md`. Only put in rules the user actually confirmed.

## Rejected / never do
- Skipping the questions and guessing the idea.
- Reinterpreting the request or adding deliverables that were not asked for.
- Building before the plan is approved.

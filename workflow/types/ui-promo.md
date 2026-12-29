# UI promo (website / app / product)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A 20–45 s vertical (or landscape) video that sells a website, app or product by showing its real interface as animated, rebuilt UI. There is no house look: invent the idea and the look for each product.

## Intake (ask, short)
- What exactly is advertised: the website/app itself, or what is on it? (A website promo sells the website's features, not the products listed on it.)
- URL or app; platform; length (default 25–32 s, 9:16).
- Voice: none / male / female. Music: the user picks from 3 previews later.
- References: any video to match? If yes, watch it first, never describe it from memory. If no, propose 3-4 new directions.
- Brand: use the product's own colours and font. Any colour or font the user dislikes?

## Pacing guide (about 30 s; choose your own scenes)
| s | Beat |
|---|---|
| 0–1.6 | Hook + one striking image that belongs to this product |
| 1.6–6.2 | The problem or tension, shown rather than listed |
| 6.2–8 | The turn: the product appears |
| 8–23 | The few features that matter most, shown in the real UI |
| 23–25.8 | Proof, if there is real proof |
| 25.8–end | One clear action (hold the last line at least 2 s) |

## Techniques that have worked (use one only if it fits the idea; do not use the whole set)
1. **One hero object carries the story.** One card/pill changes shape scene to scene (chip, chat, logo pill, search bar, full photo, form, reply, payment, CTA button). Keyframes `[t, x, y, w, h, radius]` with an ease and a small 3D tilt while moving.
2. **Real UI rebuilt, not screenshots.** Typing search bars, dropping results, counting prices, switching toggles, filling bars, popping ticks, chat bubbles with typing dots. Screenshots only inside a phone frame, and only when the exact page matters.
3. **A cursor that taps** (with a ripple) on every key action.
4. **A "wow" data moment:** globe into the country, a map with pins, a route line drawing with a counter.
5. **Type:** the product's font, weight 900, uppercase, tight tracking, 96–230 px; one accent word in the brand colour. Headlines slam in on the spoken word's onset (scale 1.12→1, blur 14→0) and leave with a lift + blur.
6. **Fill the frame:** dot grid, a dotted terrain texture at the bottom, fact chips from the site, bigger cards in the vertical centre (y 500–1500).
7. **Sound:** one clean SFX per action; music ducked about −8 dB under the voice; mix at −14 LUFS.

## Tools
- Facts and look: `scripts/site_style.js`, `scripts/site_shots.js`. References: `scripts/sheet.py`, `scripts/breakdown.py`.
- Voice and timing: `scripts/tts_edge.py`, `scripts/tts_kokoro.py`, `scripts/words.py`. Music and mix: `scripts/music_candidates.py`, `scripts/beatgrid.py`, `scripts/mix.py`, `scripts/sfxmix.py`.
- Build: start blank with `npx hyperframes init`; read `skills/hyperframes/SKILL.md`, `skills/hyperframes/references/types/launch.md`, `skills/motion-doctrine/SKILL.md`, `skills/cut-the-curve/SKILL.md`; ready blocks in `skills/hyperframes-registry/SKILL.md`.
- Taste variants: render one key frame in 4–5 fonts/palettes on one sheet (or apply 5 CSS override blocks and snapshot the same 5 timestamps) and let the user pick by number.

**Other way in:** `skills/cinetic-studio` (Cinetic) when words and ink should lead the film, with its own sound plan and review steps. HyperFrames stays the engine for ordinary promos (`workflow/TOOLS.md`).

## Quality bar
- Every number on screen comes from the product's own page (keep the URL). Derived values (a 10% deposit) are shown to the user. Example chats must still match the site's facts.
- Photos sharp (at least 1080 px, no upscaling beyond about 1.2×); crops at 1:1 pixel scale; pull frames from the product's own hero video if photos are small.
- Stills (side by side with the reference) approved before any render; then a 6 s test with sound.
- No blank or cut-off frames; the last line is held at least 2 s.

## Rejected / never do
- Generic "premium" AI look: dusk gradients, gold serif italics, glow orbs, screenshots in phone mockups, slow fades.
- Reusing the look, scenes or layout of a past video when the user did not ask for it.
- Advertising the products when the user asked to advertise the website.
- Too much empty space; low-resolution photos.
- Colours that are not the brand's (read them with `scripts/site_style.js`).
- Rendering without showing stills; skipping the side-by-side with the reference.

---
name: storycraft
description: The storytelling + filmmaking + videography + creativity playbook for planning and judging any video - short-form Reels/Shorts/TikTok, documentary, biography, ad, music-driven edit, silent/no-narration film, or AI-generated clips. Load it BEFORE writing a script, shot list, AI video prompts or edit plan, and again when reviewing a cut. It gives an operating procedure (concept, structure with 15/30/60/90 s beat timings, silent storytelling, visual design, editing and music, AI-video production) plus one merged 40-rule QA checklist with sourced [S] and heuristic [H] tags.
---

# Storycraft

One playbook for deciding what a video says, how it is shown, how it is cut, and how it is judged. Use it before any script, shot list, AI prompt or edit plan, and as the review rubric on a finished cut. For rendering mechanics use the `video-studio-kit` skill; this skill decides WHAT to make and WHETHER it works.

Detail and sources live in `references/`. Read the matching file when a rule here needs its source, its numbers, or its caveats:
- `references/story.md` - structure frameworks, character, biography, hooks and loops (section 13 there = its own 24-rule checklist).
- `references/visual.md` - silent storytelling, shot grammar, composition, Bruce Block, colour (25-rule shot-list checklist).
- `references/editing.md` - Murch, cut types, pacing data, beat grid, drop, text, safe zones, cover (24-rule edit checklist).
- `references/creative-ai.md` - idea finding, pre-production stack, per-model prompting, consistency, credit workflow (25-rule checklist).

## Confidence tags (keep them when you quote a rule)

- [S] = sourced: a source in the references states it (platform page, book text, studio guide, dataset). Sources themselves vary in strength; the reference file says which.
- [H] = heuristic: a working number or default from the research, NOT a measured law. Say "default" when applying it, and let a better reason override it.
- Every number below that has no tag is [H]. Never present an [H] number to the user as established fact.

## Order of work (with gates)

1. Concept (a) -> logline + throughline + spine. GATE: show the user the logline and the one striking image; wait for OK.
2. Structure (b) -> beat sheet with a seconds budget that sums to the exact target length.
3. Mode check (c): will it have narration, captions only, or nothing? Silent mode is first-class, not a fallback.
4. Visual plan (d) -> palette/colour script, motif, shot list.
5. Edit plan (e) -> music grid, cut density, text cards, safe zones.
6. If AI clips are used (f) -> style frames, character sheet, contact sheet. GATE: user OK before any video credits are spent.
7. QA (g) on the script, then the shot list, then the final cut. A script passes only if every applicable rule is YES.

Reviewer notes say WHAT fails ("shot 6 does not read"), not how to rewrite it. Max 3 revision rounds per stage. Keep cut shots in a "parking lot" folder.

---

## a) Concept: find the one idea

Goal: one throughline, not a list of facts. A video is a choice about what to leave out. [S: McKee "Select only a few moments but give us a lifetime"; "the weakest excuse to include anything is: but it actually happened"]

Procedure:
1. List 10 angles on the subject. Cross out the first 5 (Pixar rule 12: discount the 1st thing that comes to mind, and the 2nd-5th). Write the obvious angle down as BANNED as the opener. [S]
2. Angle finder, answer all five in one line each [H: built from Pixar rules 2, 14, 22]:
   - What does everyone already know about this subject? (banned as the opener)
   - What one fact contradicts the usual picture?
   - Who or what is a non-obvious narrator (an object, a place, a rival)?
   - What is the single striking image, the one a viewer would screenshot? Build the video backwards from it. [S: Harris "visual anchors", secondary summary]
   - Why this story, why now (one line)?
3. When stuck, write a deliberately wrong provocation ("Po: the biography is told only by the objects she left behind"), then keep the usable part. [S, de Bono]
4. Throughline sentence: "This is the story of how [subject] [verb] despite [obstacle], and what it cost." Every fact serves it or is cut. Use 4-6 facts in a 60 s video [H]. Test: is there something surprising, a larger context, or a new perspective? If none, change the angle. [S: Kurzgesagt]
5. Logline (ABT, 15-25 words): "[Subject] wanted X AND [ordinary context], BUT [obstacle], THEREFORE [action that defines the arc]." This is also the 15 s version. [S: Olson/Parker-Stone]
   - Longer-form logline: "When [inciting event], [flawed protagonist] must [goal] despite [obstacle], or else [stakes]." [S: Save the Cat]
6. Character card, one sentence each: WANT (external, filmable), NEED (internal, revealed by the climax choice, not narrated), STAKES (concrete, pictureable), OBSTACLE (a person, institution or condition you can film), TRANSFORMATION (before to after, one word each). Add a second want that conflicts with the first; the midpoint is where they collide. [S: McKee, BBC/Script Factory]
7. Fact filter (value test): a fact stays only if it changes how the viewer feels about the subject's situation. Otherwise it goes to a caption or is deleted. Birth and death dates go in captions, never the story. [S]
8. Pick ONE crunch point as the spine (BBC: strong shorts capture "a crunch point in a character's life"). Everything before is setup; everything after is consequence compressed to one line. Start late, end early. [S]
9. Relatable in 8 s: open on the person at an ordinary moment wanting something shared (to be believed, to feed a family), with one concrete object or habit. Add a small kind/funny/brave act in the first 10% for a remote or flawed figure ("save the cat"). Show one flaw under pressure. Replace "the era" with one concrete stake. [S: Stanton, Snyder; synthesis [H]]
10. Choose the arc shape and score it: Man in a hole (fall-rise), Cinderella (rise-fall-rise), Icarus (rise-fall), Oedipus (fall-rise-fall), Rags to riches, Tragedy. Score each beat -5..+5; a flat line fails. End higher than the start for hole/Cinderella. [S: Vonnegut, Reagan et al.]
11. Kishotenketsu alternative (no antagonist: a craftsperson, a building, a tradition): Ki intro, Sho development, Ten twist that RECONTEXTUALISES Ki/Sho, Ketsu resolution; four equal beats of a 60 s video [H]. Use But only at Ten. [S]
12. Pick a framework to match the subject (all three give the same beats at different resolution):
    - Leaves and returns changed (explorer, immigrant, athlete after injury): Harmon Story Circle (You, Need, Go, Search, Find, Take, Return, Change; step 6 price and step 8 change are mandatory; Find must not fully answer Need). [S]
    - Rise through obstacles: Story Spine (below).
    - No antagonist: Kishotenketsu.
13. Story Spine, 8 sentences of at most 15 words each, written BEFORE any narration or captions; write sentences 7-8 first (Pixar rule 7: ending before the middle): Once upon a time... / Every day... / But one day... / Because of that... x3 / Until finally... / And ever since then... [S: Kenn Adams via NPR]
14. Ending-first: write the final image/line, make it mirror the opening image with one thing changed (the "before/after photo"). [S: Save the Cat Opening/Final Image]

Gate output: logline, throughline, character card, spine, striking image, chosen arc shape.

---

## b) Structure: beats, timing, causality, hook, loops

### The 60 s master template (percent x runtime; scale linearly)

| 60 s | % | Beat | What happens |
|---|---|---|---|
| 0-3 | 0-5 | HOOK | Turning-point image or paradox; visual change by 1 s [H]; at most 12 spoken words |
| 3-8 | 5-13 | YOU + WANT | One trait, one ordinary-world detail, one want |
| 6-9 | 10-15 | INCITING INCIDENT | Balance breaks (Snyder Catalyst = 11% = 6.6 s) |
| 9-30 | 15-50 | COMPLICATIONS (2-3 turns) | Each joined by BUT/THEREFORE, each costs more; escalation about every 6-8 s |
| 28-32 | ~50 | MIDPOINT | False victory or stakes shift (50% = 30 s) |
| 32-42 | 53-70 | ALL IS LOST | Real loss + forced choice (68% = 41 s) |
| 42-52 | 70-87 | CLIMAX | The choice made visible as an action |
| 52-60 | 87-100 | RESOLUTION + PAYOFF | Answer the hook, mirror the opening, loop line |

Percentages are targets, not laws; use them as a diagnostic after drafting (Snyder's own sheet is criticised as formulaic). [S for percentages; mapping to seconds is derived [H]]

### Scaled versions

| Runtime | Use |
|---|---|
| 15 s | Hook (0-2 s) + one BUT + one THEREFORE + payoff = the ABT sentence. Catalyst 1.7 s, midpoint 7.5 s, low point 10 s, final image 15 s. A seamless loop is worth building at this length. |
| 30 s | Hook 0-2 s, setup + incident by 3.3 s (11%), one complication, midpoint 15 s, low point ~20 s, climax by 26 s, payoff + button to 30 s. One build, one drop. |
| 60 s | Table above. 20-28 shots. |
| 90 s | Same percentages (catalyst 9.9 s, midpoint 45 s, low point 61 s, final image 90 s) plus one extra complication turn; lengthen each act, keep one stop-down before the final act. |

Music-driven overlay at 120 BPM (1 beat 0.5 s, 1 bar 2 s, 4-bar phrase 8 s, 60 s = 30 bars) [H]: hook bar 1 (0-2 s); Act 1 setup 2-20 s (bars 2-10); Act 2 conflict 20-38 s (bars 11-19); stop-down 38-40 s (bar 20); Act 3 payoff and drop at 40 s (bars 21-28); button 56-60 s (bars 29-30). This is the same story, just snapped to the bar grid.

### Causality: BUT / THEREFORE

- Write the beat list. Between every consecutive pair write the connector: BUT, THEREFORE, SO or BECAUSE OF THAT. "And then", "also", "meanwhile" are forbidden (unless meanwhile creates a BUT). A forbidden link means rewrite the beat so it is caused by or opposed to the previous one. [S: Parker/Stone]
- List-shaped content ("born, studied, married, discovered, died") fails (AAA). Random detail "despite, however, yet" fails (DHY). [S: Olson]
- Distribution in 60 s: AND section at most 15 s; first BUT by 15-18 s; then alternate THEREFORE/BUT about every 8-12 s. [H]
- Each complication is a gap: "expected X, got Y". Each beat has a value tag at start and end; start = end means cut or merge. Stakes test: if they fail, does life go back to normal? If yes, rewrite the stakes. [S: McKee]
- Pixar #19: coincidence that gets the hero INTO trouble is fine; coincidence that gets them OUT is cheating. Mark real-life luck openly or cut it. [S]
- Do not structure by chronology unless chronology is the cause chain (cradle-to-grave warning). [S: Sorkin, secondary]

### Hook (first 1-3 s)

- Hook = visual + text + audio together; by 1.0 s a visible change [H, tightened from TikTok's 2 s window]; by 3.0 s the viewer knows the topic or the question [S: Meta/TikTok]. Hook types: value promise, statement of intent, question/invitation (Meta), or in-medias-res image of the turning point (mine [H]). [S]
- Open with the payoff or the question, then go back to the start (flash-forward). [S: Instagram]
- First frame is the strongest image: never black, a logo, a title card, a date, "Hi guys" or "Today we will talk about". [H as a ban list; derived from hook data]
- Sound-off design: assume the viewer has sound off. Meta: captions raised view time about 12% on average; 41% of videos "basically meaningless without sound" (2016 feed ads, not Reels). [S]
- Silent/music edit, no speech: the speech lift is unavailable, so the hook is image + on-screen text + a music hit landing at 0.0-0.5 s; show a face in the first 3 s if it is about a person (+10.1% 10-second retention, correlational Facebook brand Reels data). [S]
- Do not answer the hook question before 80% of runtime.

### Open loops and payoff

- One MAJOR loop in the first 3 s (a specific, answerable question), closed in the last 8-12 s. One or two MINOR loops mid-video, each closed within 6-10 s [H]. Test: can you write the answer in one sentence? If not, the loop is fake. Every loop gets a tagged payoff line. Never promise what the video does not deliver. [S for the principle (Loewenstein, Stanton, McKee set-up/payoff); numbers [H]]
- Re-hook at about 33% and 66% of runtime (about 20 s and 40 s in a 60 s video): a reveal, a number, a question or a scale jump. [S: Instagram "hook them then hook them again"; placement [H]]

### Loop ending

- Under 15 s: build a true seamless loop (last image = first image or its graphic match; last bar resolves into bar 1). 30-90 s: soft loop - the final shot echoes the opening composition or text line; the last note is short and dry. [S for the 7 s-and-under loop lift (+18.7% replays, Facebook); the rest [H]]
- Biography loop line: open on the plaque, end with the child at the cliff; or open "She was twelve" and end with the line that completes it.
- Never end on "thanks for watching / subscribe / follow" or a fade to black. Put the call to action in the caption. [S/H]

---

## c) Silent storytelling (first-class mode)

"Storytelling without dialogue is the pure form of cinematic storytelling... the audience wants to work for their meal." Default stance: show, never tell. [S: Stanton]

Core rules:
1. 2+2, not 4: carry every story fact with TWO visible clues and no caption. Never write "gifted child"; show a toddler staring up at a stupa and a small hand copying its tiers in dust. [S]
2. Mute test: write each shot's function as ONE verb + ONE meaning ("shows he is gifted"). It must read with sound off; if it fails, redo the shot, do not add a line. [S/H]
3. Pantomime and placement: story is carried by action and body language; camera placement does the work (Keaton, Chaplin's City Lights meeting told "through action alone"; Murnau's The Last Laugh with about one intertitle). [S]
4. Restraint: no generic mugging or "thinking pose". Show thought as eyes tracing something in the scene; show emotion by head tilt, speed of movement and the object they cherish (WALL-E: Stanton's team studied Chaplin/Keaton). [S, secondary]

How to convey, without narration:

| Need | Silent technique | Source |
|---|---|---|
| Exposition (who/where/when) | Costume, architecture, landscape, props in the first ~10 s; map or one card only if images cannot carry it | [S] Block |
| Time passing | Repetition with change: the same ritual shown at 4 ages (hands carving the same figure at 17, 30, 45, 60); cut faster for young years, slower for old | [S] Up montage |
| Time passing (alt) | Staging over time: characters blocked farther apart, bigger table, more props, high-key to low-key (Kane breakfast) | [S] weak source |
| Time/place jump | Graphic match cut: match shape, direction and screen position across the cut (2001 bone to satellite); align the matched element within about 5% of frame width, no dissolve | [S] / [H] number |
| Emotion | Kuleshov: neutral face, then what they see, then reaction. Generate a neutral-face shot and a separate "what he sees" shot; the cut does the acting. Use for mood/valence, not a precise emotion | [S] mixed replication |
| Growth / status change | Costume and prop states: at least 3 distinct looks for 3 life stages, plus one constant identity anchor (tool, bell, wrap) | [S]/[H] |
| Journey | Left-to-right travel in every clip, one deliberate right-to-left shot for looking back; extreme wide with the hero under 10% of frame height; optional single map insert with a route line | [S]/[H] |
| Importance, loneliness, scale | Scale contrast: tiny hero in EWS early, monument dwarfing the hero in the climax at a comparable ratio; negative space with more than half the frame empty | [S] |
| Cohesion and payoff | Motif / setup-payoff: 1 recurring object (max 2), planted by about 15 s, repeated at least 3 times with variation, paid off in the last 10 s. One accent colour reserved for it (Schindler's red coat, Paperman's red) | [S] Block |
| Pause and breath | "Ma": 2-3 s of non-plot stillness (wind, breath, hands, light) after a peak and before the final act | [S] Miyazaki; 2-3 s [H] |
| Mood / meaning of place | Colour and light as story (sepia youth, richer prime, muted hardship) | [S] Docter |

Docter's Up lesson: they cut the first montage from about 20 minutes to what was essential and removed sound effects; silent images read stronger "because of what wasn't said." [S, LA Times]

Text vs none:
- Default is no text. A card is allowed only for a fact the images cannot carry (a date, a place name, a number).
- At most 2 title cards in 60 s, each about 6 words or fewer, held long enough to read (formula in e). At most 1 map or document insert, and it must show a route or relationship, not decorate. [H]
- In a silent biography the text cards ARE the narration: write them first, 6-10 words each, and make them a story (BUT/THEREFORE), not a list of facts. [H, from the Kurzgesagt/Harris pattern]
- Never rely on a video model to render text, dates, signs or logos; add them in the edit. [S/3RD]
- Music-free vs music: a silent video can still have sound design (ambience, SFX). If "silent" means no audio at all, discard every AI-generated audio track. [H]

---

## d) Visual design

### Shot size, angle, lens (assign one reason per shot)

| Choice | Means | Use |
|---|---|---|
| EWS / wide | Subject small, scale, distance; wide can dwarf | Establish location, obstacle, reflective pause |
| Medium | Balanced, buffer before a close-up | Action and relationships |
| Close-up | Emotion and reaction | Decision, realization |
| Extreme close-up | Tiny details, no breathing room | Hands, eyes, the prized object |
| Low angle | Power, reverence, awe, childlike wonder | Ruler, monument, hero's triumph |
| High angle | Weakness, isolation, low point (or awe looking down on scale) | Vulnerability |
| Dutch | Imbalance, disorientation | Only for real disorientation |
| Wide lens (24-35 mm) | Depth, scale, isolation, grand reveal (with low angle) | Environment, reveal |
| Telephoto (70 mm+) | Compresses space, isolates subject, pressure, observer feel | Crushing journey, mystery |

Context changes meaning ("the context of the scene has a direct impact"); pair a low angle on one character with a high angle on the other for power. [S: StudioBinder]

Establishing pattern: first shot of each new location is wide/EWS; later shots there are tighter; insert details at the moment of importance; typical coverage per scene = establishing wide + one medium + one detail insert. Adjacent shots of the same subject differ by at least one size step or 30 degrees. [S]

### Composition
- Subject on a thirds line; leading lines (road, river, hallway) point at destination or direction of travel; frame-within-frame (arch, gate, door) at thresholds and for confinement; negative space for loneliness and scale. [S]
- Reserve room where the camera will move (push-in needs central space, a pan needs room on the leading side). [H]

### Camera movement
- Every move is motivated (eyeline, action, reveal, decision). Default static. Push-in is saved for the 1-2 moments of decision or realization, ideally after a static stretch. Crane/tilt-up is held back for the final reveal. No decorative orbits. [S]
- One main move per shot; add a pace word; say what stays still. [S: Kling, PixVerse]

### Screen direction
- Keep outbound travel left-to-right in every shot; a flip is a deliberate beat, preceded by a neutral shot (toward/away from camera) or a visible turn. Left-to-right as "progress" is a convention, not universal. [S, with caveat]
- 180-degree rule: stay on one side of the line between two subjects or along the direction of travel. In a two-person exchange A looks one way, B the opposite. AI models pick random directions per clip, so STATE direction in every prompt. [S/H]

### Bruce Block: contrast and affinity, intensity graph
- Components: space, line, shape, tone, colour, movement, rhythm. Contrast in a component raises visual intensity; affinity (similarity) lowers it. [S: Block ch. 9; other chapters not read]
- Procedure: score story intensity 0-100 per beat; plan the visuals so contrast (tone, space, movement, rhythm) rises with the score; the climax is the highest-contrast shot and visibly different from its neighbours; the ending drops to affinity (longer, slower, lower contrast). Define the visual "rule" in the exposition so the break at the climax reads (The Shining: deep space and red early, flat space and green in room 237). [S]
- Example graph: childhood 10, departure 35, crossing 60, first success 45, patron's court 70, great reveal 100, quiet final image 10. [H example]

### Colour script and light
- Before shot 1 write one palette line per location/emotion as hex codes, bake it into every prompt, and break it only at a story turn; reserve one accent colour for the symbolic object. [S: Pixar colour scripts; hex format [H]]
- Saturated = energetic, desaturated = serious; warm red = danger, cool blue = melancholy; high-key = airy, low-key = dramatic. [S: StudioBinder]
- Light sentence: name the SOURCE and DIRECTION and reuse the identical sentence in every shot of a scene ("single candle key light from the right, soft blue shadow fill"). Three-point reference: key about 45 degrees, key:fill about 2:1 for a cinematic look. [S]

### Shot-list columns (a row with a blank column is rejected) [H]
`# | start-end s | size | angle | lens | ONE move | screen direction | ONE subject action | story verb | light | palette tag | motif tag | engine (still+code / I2V) | text card`

---

## e) Editing and music

### Priority of a cut: Murch's Rule of Six [S, primary text]
Emotion 51%, Story 23%, Rhythm 10%, Eye-trace 7%, 2D plane 5%, 3D space 4% (Murch: "slightly tongue-in-cheek"). When criteria conflict, sacrifice from the bottom up. A cut that is off the beat but right in feeling beats an on-beat cut that is wrong. In music edits beat accuracy matters more than 10% [H], but never keep a beat-perfect cut that shows the wrong image. Keep the subject's focus point in about the same screen area across a cut (eye-trace).

Blink rule: cut where a thought ends, after the viewer has taken the information in (face read, caption read). Big visual change = full stop (put on a phrase boundary); small change = comma (mid-phrase). Minimum dwell = reading time plus about 0.5 s. [S]

### Cut types and when
| Cut | Use | Rule |
|---|---|---|
| Hard cut | Default; at least 80% of cuts | On the beat [S: about 99% of film transitions since the 1970s are plain cuts] |
| Cut on action | Between two moving elements | Cut at mid-motion, keep direction (L-R stays L-R) [S] |
| Match cut | Time jumps in a biography | Matching element within about 5% of frame width, same scale, no dissolve [S/H] |
| Jump cut | Speed, rhythm | Only if repeated and on the beat so it reads as style [S] |
| Smash cut | The single biggest turn | At most 1-2 per 60 s, pair with an audio drop-out [S/H] |
| Cross-cut | Two timelines or rivals | Shorten the alternation each round (4, 2, 1 bars) to build tension [S/H] |
| Dissolve | Time passage | 1-2 beats, at the quiet start of Act 1 only [H]. Fade to black only once, at the end, and not if the video should loop |
| Split edit (J/L) | SFX/ambience only, since music is the continuous audio | SFX starts 6-12 frames (0.2-0.4 s) before the picture; beat-hit cuts stay hard [S/H] |

Same-subject consecutive clips differ by at least one shot-size step, 30 degrees, or 25% crop/scale; otherwise mark it as a deliberate jump cut. [S/H] Portrait shots have no fixed meaning (Kuleshov): put the reaction after the event image so the face reads as responding. [S]

Transitions: at most 3 different types per video; each non-cut transition has a stated job (time jump, section end, graphic match, motion match); none longer than 1 beat except Act 1 dissolves. No cube spins, page peels, glitch packs. For velocity-matched seams use the local `cut-the-curve` skill. [H]

### Pacing numbers
- Feature average shot length fell from about 10 s (1930s-40s) to under 4 s after 2000; trailers about 1.4 s (unreviewed thesis). [S: PMC study; trailer figure weak]
- Target for a 15-90 s music short [H]: median shot 2-3 s (use median, not mean); calm sections 3-4 s (1-2 bars at 120 BPM); builds 1-2 s; climax 0.5-1 s in bursts of 4-8 beats; 20-28 shots per 60 s; no shot under 0.5 s except one flash run of 3-4; no shot over 4 s without a visible change.
- Variation beats speed: a constant cut rate reads flat. Pacing had "minimal impact" on retention in a Facebook brand-Reels dataset, so do not cut frantically. [S]
- Visible change (cut, push, text beat, colour, overlay) at least every 3-4 s: "every 2-4 s" is creator folklore with no platform source - a safe default only. [H]
- Hold the emotional peak at least 2 bars (4 s at 120 BPM) even if the rhythm is faster. [H]

### Cutting to music
1. Get the true BPM (60/BPM = seconds per beat; detectors report double or half time, sanity-check by ear). Anchor the grid on the first real downbeat, not the file start. [S, secondary]
2. Cut on bars, not every beat: 4 bars per shot for verses/calm, 2 bars for pre-chorus, 1 bar for chorus/drop, half-bar or less only in 4-8 beat bursts. At most 3 equal intervals in a row; change the interval at each section boundary. [S, practitioner]
3. Big changes on phrase starts (bars 1, 5, 9, 17); small changes on beats 2 and 4. Let a fill run and cut on the downbeat after it. Place a cut exactly on the beat or 1-2 frames BEFORE it, never after. At least 70% of cuts on a downbeat. [S/H]
4. Words beat bars (lyric between beats), rubato or beatless intros: cut on phrasing instead. In-shot movement (a hand hitting a table, a light switching on) can carry the beat without a cut. [S, practitioner]
5. Eisenstein: music edits are metric montage by default; lift them by also cutting when movement peaks (rhythmic) and matching picture mood to music mood (tonal). [S]

### Drop, silence, sound
- Find the track's strongest energy jump (RMS or spectral flux); that downbeat gets the biggest visual change (scale jump, colour change, smash cut, hero image, impact SFX). The 1-4 beats before it are quieter or held ("everything before it slightly longer than it needs to be"). Add a 1-beat to 1-bar stop-down with a held still frame; never cut audio mid-phrase without a fade of at least 1-2 frames. [S, practitioner / H]
- Silence is a weapon: the loud lands because the half second before it was nearly silent. [S, practitioner]
- Murch's two-and-a-half rule: no more than 2 simultaneous same-kind effects (plus a partial third) under the music. A transition SFX peaks on the cut frame (within 1-2 frames). [S]
- Loudness: about -14 LUFS integrated, 1 dB true-peak headroom for social; the local sound-effects skill uses -16 LUFS. Ask which the delivery needs. [S, conflict noted]

### Text: size, timing, captions
- Card: 3-7 words, at most 2 lines. Display time = max(1.0 s, 0.4 s + characters / 16). Example: "He walked 400 km to change one village" = 38 characters, 2.8 s. Never under 0.83 s (20 frames at 24 fps), except one-word beat hits (0.5 s) inside a run. [H, derived from Netflix 20 characters/s adult max; 16 chosen for distracted scrollers]
- Do NOT follow TikTok's "5-10 words per second" caption guidance (about 3-4 words/s is real reading speed). [S, conflict noted]
- Sync text-in to a beat or the cut (within 2 frames); text-out on the next beat or the cut. Do not put text over faces or across a shot change unless the meaning continues. [H]
- Bold sans-serif, at least 64 px at 1080x1920 (64-80 px body, 100-140 px one-word hits), white with a 6-8 px dark outline or backing. Sizes are third-party [H]. Text overlays on music-backed Reels improved retention (+4% at 3 s, +9.8% at 30 s). [S]
- Captioned dialogue: Netflix timed-text limits - 20 characters/s adults, max 7 s per event, min 2-frame gap. [S]

### Safe zones (1080x1920)
- Meta (official): keep about 14% top (269 px), 35% bottom (672 px), 6% each side (65 px) clear of text, logos, key elements. [S]
- TikTok has ad safe-zone templates; pixel values are third-party (about 130 top / 484 bottom / 44 left / 140 right for in-feed ads). YouTube Shorts: no official spec found. [S/H]
- Universal box: all text, logos and key features inside x = 80-940, y = 270-1250 (860 x 980 px). Right 140 px column reserved for like/share buttons; nothing important in the bottom 670 px. Verify with a safe-zone overlay render before delivery. [H, strictest of the sources]

### First frame and cover
- Frame 0 is already a strong readable image: mean luma above 25/255, no fade-in, no logo. Same image (or a deliberate variant) for frame 0 and cover. [H]
- Cover key content in the centre band y = 420-1500, which survives both 3:4 and 1:1 profile-grid crops (TikTok crop is reported both ways), and also sits inside the safe box. [H]

---

## f) AI-video production

Principle: stills are cheap, video is expensive. Approve the film as stills, then spend video credits only on shots where real motion adds meaning (a hand writing, a flame, a head turn, a reveal).

### Pre-production stack, with gates
1. Idea sheet + logline + spine (a). GATE: user OK.
2. Treatment: 5-8 sentences covering tone, style, palette, what the viewer feels at the end.
3. Beat sheet with seconds budget (sums exactly to the target length). 60 s silent default: 12 shots x about 5 s [H].
4. Lookbook: 3 style frames in the chosen art style + character sheet (front, three-quarter/side, back, one detail/prop close-up; expression row if faces matter) + location reference + palette swatches. Lock them. [S/3RD]
5. Colour script: one hex per beat. [H]
6. Storyboard: one cheap still per shot (3 candidate stills per shot is fine), all on ONE contact sheet in the final aspect ratio. GATE: show it to the user and wait for OK before any video credit. [S/H; user rule: preview before batch]
7. Shot list (columns in d).
8. Animatic: stills on a timeline with planned durations and text cards, silent. Judge pacing here and change it here.
9. Generate video only for shots the animatic proves need motion. Smoke-test 2-3 shots in the chosen style first (hand-drawn/illustrated styles may get line-boil or 3D-ification; no official source covers this). [H, matches the user's standing rule]

### Engine choice per shot
- (A) still + code motion (slow push, parallax, Ken Burns, line-draw, text) = free. (B) image-to-video = credits.
- Start with at most 40-50% of shots as I2V; more only if the user approves. [H] Render text, dates, maps, charts, logos in code, never by the video model. [S/3RD]
- Credit budget: stills = 3 candidates x S shots; video = I shots x k attempts, k capped at 2-3, then fix the keyframe instead of re-rolling. Example: 12 shots, 5 I2V shots x 2 attempts = about 10 generations instead of 48. [H]
- Test the hardest shot first (hands, multi-character, fast motion). Log every attempt: prompt, settings, cost, filename. Change ONE thing per retry. Check free/credit tiers and per-second pricing at run time (not researched).

### Keyframe rules (image-to-video)
1. The image is the first frame and carries composition, subject, light and style; the prompt describes ONLY motion, camera and timing. Do not re-describe the image. [S: Runway, Kling, PixVerse]
2. Clean, artifact-free keyframe; blurry hands or faces get worse when animated. Pick a pose that already "reads as about to move". Remove motion-blur or dust cues if you want a static subject. [S]
3. Generate in the final aspect ratio. First+last frame control (Flow "Frames to video", Hailuo-02, Seedance) when both ends matter; match dimensions. Chain longer sequences: last frame of clip A = keyframe of clip B, then trim the shared frame. [S/3RD]
4. Clips 4-6 s (generate a little long, use the best 2-4 s); vary shot lengths 2-6 s in the edit. Unwanted cut inside a clip: add "Continuous, seamless shot". [S/3RD]

### I2V prompt template (copy; fill the {} fields; delete unused lines)
```
KEYFRAME: {path/id of approved still}  (do not re-describe it)
MOTION (one subject action, physical, how fast): The {the subject / the woman / the pen / the page} {verb phrase}, {pace word: slowly | at walking pace | once}.
SCENE MOTION (one, optional): {dust motes drift / candle flame flickers / curtain sways once and settles}.
CAMERA (one move): {Locked-off camera, the camera remains still. | Slow push-in toward {focus}. | Slow pull-out revealing {context}. | Slow pan right.}
TIMING (optional): {0-2 s hold, then ...} or "The motion ends with {end pose}, then holds."
STYLE LOCK (same words every shot): {hand-drawn ink and watercolour on cream paper, visible line wobble, flat shading}; {light sentence}.
CONSISTENCY (one rule, positive): {The face and clothing stay identical to the keyframe. One continuous shot.}
DURATION: 4-5 s.  AUDIO: off / ignore.
```
Filled example (shot 6): "The woman lifts her quill from the page and looks up, slowly. Candle flame flickers once. Slow push-in toward her face. Hand-drawn ink and watercolour on cream paper, visible line wobble, flat shading; single candle key light from the right, soft blue shadow fill. The face and clothing stay identical to the keyframe. One continuous shot." Keep it to about 80 words or fewer. [S]

Master anatomy for text-to-video: `[Shot size + angle] of [SUBJECT: concrete visible traits] [ACTION: one verb, how fast] in [SETTING + time], [LIGHT: source + direction + quality], [CAMERA: one move + pace], [STYLE: medium + palette], [CONSTRAINT: one continuous shot, stable face].`

Anchor block (paste at the top of EVERY keyframe and video prompt; same image model for all stills): STYLE line + PALETTE hex list + CHARACTER line (+ "see ref sheet NAME_v1") + LIGHT line. [S/3RD, synthesis [H]]

### Camera words that work
Locked-off, push-in/dolly in (emphasis), pull-out (reveal, isolation), pan, tilt, truck, handheld (realism), aerial (scale). One main move per clip; do not stack ("push in, pan left, tilt up, rotate, zoom"); no pan against fast opposite subject motion; fast spins morph, so build energy in the edit instead. Only moves a real rig could make. Dolly changes perspective, zoom only magnifies. [S]

### Per-model notes
| Model | Structure and quirks |
|---|---|
| Veo / Flow | Style first, then framing + motion, lighting, character description, location, action; audio in separate sentences or omit; negatives as nouns ("wall, frame"), not "no/don't"; clips 8 s. Flow Ingredients (reference images, @name) up to about 3 per prompt (June 2025 figure, re-check live); frames-to-video for first+last. Editing terms (match cut, rack focus) unreliable - cut in the editor. [S: Google] |
| Kling | Subject + Movement, Background + Movement; name ONE exact physical motion, not a feeling; "camera locked off" first, add camera move only after a static version works; if it underperforms simplify to one motion. Kling 3.0: up to 15 s, up to 6 shots, define subjects at the start, create an Element and turn on Bind Subject. Ignore the promotional benchmark numbers. [S] |
| Hailuo (MiniMax) | Subject, one visible action, setting, light/look, camera, continuity. Bracket commands on 2.3/02: [Push in] [Pull out] [Pan left/right] [Truck left/right] [Pedestal up/down] [Tilt up/down] [Zoom in/out] [Static shot] [Tracking shot] [Shake], at most 3 per bracket; newer H3 undocumented, use natural language. No negative field: state constraints positively. I2V: image carries looks, prompt only motion. Max 2000 chars. [S/3RD] |
| PixVerse | 50-80 words (S1 subject+action+location; S2 camera+style; S3 constraints); replace "cinematic" with a named cue (lighting setup, lens, palette, material); "fast" degrades output, describe physical motion; I2V = motion + camera + one consistency rule; positive constraints ("Face remains stable. Lighting remains consistent with no flicker."). [S: vendor blog] |
| Seedance | Subject, Action, Camera, Style (+ Constraints), 60-100 words; do not mix camera movement and subject movement in one clause. Third-party guidance only, not ByteDance docs. [3RD] |
| Runway | Prompt almost entirely motion, add one element at a time, positive phrasing ("Locked camera. The camera remains still."), "The camera [motion] as the subject [action]." [S] |

Negatives conflict: Kling's page suggests negative keywords; Runway, PixVerse, Hailuo say negatives backfire or are not a field. Default to positive constraints everywhere; test negatives only on Veo (nouns) and Kling. [S]

### Character and style consistency
1. Reference set BEFORE any shot, reused unchanged. Images anchor; adjectives are ambiguous. Attach the character sheet to every shot containing that character (Flow @name/Ingredients, Kling Element + Bind Subject, or equivalent). [S/3RD]
2. Change ONE variable between consecutive shots with the same character (setting OR angle OR lighting). Shorter clips drift less. [3RD]
3. Simple character design (a few distinguishing marks) drifts less; put detail in the background. Anchor identity on a costume/prop (bell, chisel roll, wrap colour) that survives face drift; cover face drift with backs, hands, silhouettes, reaction cutaways. [H]
4. Put all keyframes on one contact sheet; if two look like different artists, regenerate the odd one from the style frame as a reference. [S/H]

### Avoiding the AI look
- Morphing mid-clip: one subject, one action, one camera per generation; build sequences by cutting. Drifty slow-motion: state pace and physics ("natural speed", "walking pace"); avoid "cinematic, graceful, ethereal". [3RD]
- Hands: simple visible poses, resting or holding one object, or frame them out. Plastic faces: drop "beautiful, flawless, ultra realistic 8K", describe ordinary detail, add light grain; for illustration ask for line variation, paper grain, imperfect edges [H].
- Light from nowhere: name source + direction. Garbled text: do it in code. Jitter: add a pace word and name what stays still. Slick equal-length shots: vary 2-6 s and cut on action.
- Long prompts get partly ignored: 50-80 words, important things first, a stubborn element gets its own short sentence.
- Review at full playback speed; stills hide motion problems.

---

## g) QA CHECKLIST (merged, 40 rules)

Run on three passes: SCRIPT (rules 1-13), SHOT LIST (14-26), FINAL CUT (27-36), AI PRODUCTION (37-40, when AI clips are used). Each is yes/no. [S] = sourced, [H] = heuristic. Numbers are for a 60 s runtime; scale linearly for other lengths. If a rule does not apply (no music, no AI clips), mark N/A, never skip silently.

Concept and structure (script pass)
1. [S] A one-sentence ABT logline (And... BUT... THEREFORE..., 15-25 words) and a one-sentence throughline exist before any image is generated.
2. [S] The first 5 angles were listed and discarded; the obvious opener is written down as banned; one striking image is chosen.
3. [S] All 8 Story Spine sentences exist (at most 15 words each), the ending was written first, and the final image mirrors the opening image with one change.
4. [S] Connector test: every consecutive pair of beats is linked by BUT/THEREFORE/SO/BECAUSE OF THAT; zero "and then"; no list-shaped (born-studied-married-died) content; not cradle-to-grave unless each step causes the next.
5. [S] Every beat has a value shift (start differs from end) and each complication states "expected X, got Y"; the arc maps onto one named shape with -5..+5 scores and is not flat.
6. [S] Character card complete (WANT, NEED, STAKES, OBSTACLE, TRANSFORMATION, one sentence each); the want is visible as an action or object within 10 s; stakes are concrete (failure means life does NOT go back to normal).
7. [S] The subject makes at least one choice under pressure that reveals the need, and at least one flaw or failed attempt is shown; every beat has the subject DOING something.
8. [S] A human detail or "save the cat" beat occurs in the first 10% for any historical or remote figure.
9. [S] Timing: inciting incident by 6.6 s (+/-3), first BUT by 15-18 s [H], midpoint at 30 s (+/-4), low point at 41 s (+/-5), climax complete by about 52 s, and the last 8 s are only resolution + payoff + loop line.
10. [H] The single turning-point moment gets the most time (10-15 s of 60 s) and a named visual anchor (image, document or object); every fact has an anchor before its line is written.
11. [S] Facts pass the value test (a fact that does not change how the viewer feels about the situation moves to a caption or is cut); 4-6 facts in 60 s [H].
12. [S] Loop accounting: one major loop opened in the first 3 s as a specific answerable question, answered only after 80% of runtime; every minor loop (6-10 s) has a tagged payoff; nothing promised is undelivered.
13. [S] Hook: by 1.0 s [H] something visibly changes; by 3.0 s the viewer knows the topic or question; the hook is a value promise, statement of intent, question, or in-medias-res image; no logo, greeting, date, or title-card opener; a face is visible for at least 1 s in the first 3 s if the video is about a person.

Silent storytelling and visual design (shot-list pass)
14. [S] Mute test: every shot has a one-verb + one-meaning story function, readable with sound off; the whole video is understandable muted (captions on every spoken line if narrated).
15. [S] 2+2: each story fact is carried by two visible clues, never one clue plus a caption; exposition (who, where, roughly when) is readable by image alone within about 10 s.
16. [S] Time passage is shown by change in a repeated ritual, costume/age/prop change, environment change or a match cut, never only by an on-screen date; cut tempo quicker for energetic years, slower for old age.
17. [S] Every major reveal is built as subject close-up, then what they see, then reaction; no emotion depends on one ambiguous AI face.
18. [S] Motif: 1 recurring object (max 2), planted by about 15 s, repeated at least 3 times with variation, paid off in the last 10 s; one accent colour reserved for it; nothing planted is left unpaid.
19. [H] Cards and inserts: at most 2 title cards (about 6 words max each, only for facts images cannot carry) and at most 1 map/document insert that shows a route or relationship.
20. [S] Shot sizes: the first shot of each new location is wide/EWS and later ones tighter; no two adjacent shots share the same size AND nearly the same angle (differ by one size step or 30 degrees); each angle and lens choice states its reason.
21. [S] Scale: the hero is dwarfed in at least one EWS (under about 10% of frame height [H]) and at least one shot uses more than half empty frame; in the climax the monument dwarfs the hero at a comparable ratio.
22. [S] Composition: subject on a thirds line, leading lines toward destination, a frame-within-frame at each threshold crossing.
23. [S] Screen direction: every outbound travel shot moves the same way (L-to-R by default); any flip is a deliberate beat; eyelines in a two-person exchange are opposed; the direction is written in every AI prompt.
24. [S] Camera: each move has a written motivation; default static; push-in reserved for 1-2 decisions; exactly one main move per clip; no decorative orbits.
25. [S] Palette (hex per location/emotion) and one light sentence (source + direction) are written before shot 1 and baked into every prompt, broken only at a story turn; include a "ma" beat of 2-3 s non-plot stillness after a peak [S, number H].
26. [S] Intensity graph: each shot scored 0-100; contrast rises with the score; the climax is the highest-contrast shot and visibly different from its neighbours; the last shot drops to affinity (slower, longer, lower contrast) and echoes the motif or first frame. The shot list has all columns filled (blank column = reject).

Editing, music, delivery (final-cut pass)
27. [S] Cut priority: emotion over story over rhythm; the emotional peak shot is held at least 2 bars (4 s at 120 BPM) [H]; no cut lands before the information in a shot has landed (reading time plus about 0.5 s).
28. [H] Pacing: median shot 2-3 s, range 0.5-4 s, 20-28 shots per 60 s; no shot under 0.5 s except one flash run of 3-4; something visible changes at least every 3-4 s; no static shot over 3 s in the first 3 s.
29. [S] Beat grid: every cut on a beat or at most 2 frames before it, none after; at least 70% on downbeats; not every beat has a cut; no more than 3 equal consecutive shot lengths; the interval changes at each section boundary; big visual changes only on phrase starts (bars 1, 5, 9, 17).
30. [S] The strongest visual change (hero image, scale jump, smash cut) is on the drop downbeat, preceded by a stop-down or hold of 0.5-2 s; re-hooks at about 33% and 66% of runtime (reveal, number, question, scale jump).
31. [S] Transitions: at least 80% hard cuts; at most 3 transition types; each non-cut has a stated job; none longer than 1 beat except Act 1 dissolves (up to 2 beats); consecutive same-subject clips differ by one size step, 30 degrees or 25% crop/scale (or are a marked jump cut).
32. [S] Sound: at most 2 same-kind SFX at once under the music; each transition SFX peaks on the cut frame (within 1-2 frames); loudness target (-14 or -16 LUFS) measured on the exported file, not assumed.
33. [H] Text cards: 3-7 words, 2 lines max, duration = max(1.0 s, 0.4 s + characters/16), never under 0.83 s (except one-word hits in a run), in and out on a beat or cut within 2 frames, not over faces; bold sans-serif at least 64 px (1080x1920), white with a dark outline or backing.
34. [S] Safe zones: all text, logos, key features inside x = 80-940, y = 270-1250; nothing important in the right 140 px or the bottom 670 px (Meta 14/35/6 is official; the box is the strictest merge [H]); verified by an overlay render.
35. [H] Frame 0 is the strongest readable image (mean luma above 25/255, no fade-in, no logo); a hook text or visual statement is on screen by 1.0 s and the first music hit lands within 0.0-0.5 s; cover frame key content lies in y = 420-1500 and matches frame 0.
36. [S] Ending: echoes the opening composition or text line and ends on an image, not black; no "thanks for watching/subscribe" outro; 15 s or less = seamless loop to frame 0; the audio ends dry (no long tail).

AI-video production (apply wherever AI clips are used)
37. [S] No video credit is spent until: logline approved, style frames + character sheet + palette locked, ONE contact sheet of all storyboard stills approved by the user, and a silent animatic reviewed; max 3 revision rounds per stage; cut shots go to a parking lot.
38. [S] Every prompt starts with the same anchor block (style, hex palette, character, light); no "cinematic / beautiful / 8K / ultra realistic" without a concrete cue replacing it; constraints are positive ("camera remains still", "face stays identical"), negatives only as Veo-style nouns.
39. [S] I2V prompts describe motion and camera only (keyframe not re-described), at most about 80 words, one subject action + one camera move; the character sheet is attached to every shot with that character; only one variable changes between consecutive same-character shots; clips are 4-6 s; at most 2-3 attempts per shot, then fix the keyframe.
40. [H] AI workflow: hardest shot generated first after a 2-3 shot smoke test in the chosen style; I2V is at most about half of the shots unless the user approves more; all text, dates, maps and logos are rendered in code; no AI audio kept in a silent film; final review at playback speed with a final-frame contact sheet checked for style drift.

---
## Known conflicts and gaps (read before trusting a number)

- Beat timings differ slightly across sources; this skill uses the story.md percentages as base and the editing.md template as the bar-snapped overlay. "Change every 2-4 s", "65% decide in 3 s", "0.8 s pattern interrupt" have no primary source (defaults only); pacing barely moved retention in the one dataset found (Facebook brand Reels, correlational).
- Loudness -14 vs -16 LUFS; TikTok "5-10 words per second" is wrong; TikTok profile crop 3:4 vs 1:1; Shorts has no official safe-zone numbers. Kuleshov replication is mixed: use it for mood, not precise emotion.
- Many silent-film, Pixar, Kurzgesagt, Harris and Vox claims come via secondary write-ups; open the source URLs in references/ before quoting them publicly. AI pricing/credit costs were not researched; Flow Ingredients limits may be outdated.
- Example subjects in references (Anning, Araniko, Ada Lovelace) are illustrations from general knowledge; fact-check any real subject before publishing.

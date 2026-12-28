# 3. Editing, rhythm, music and short-form retention

Research date: 2026-11-15. Target use: an AI agent editing 15-90 s vertical (1080x1920), music-driven, mostly silent (no narration) videos.

Confidence tags used below:
- [PRIMARY] read in the original text or an official platform page during this research.
- [DATA] a named dataset or study, read in full or in part.
- [SECONDARY] a blog, vendor or explainer. Treat as practitioner opinion.
- [DERIVED] arithmetic or a combination I made from sourced facts. Not stated by any source.
- [UNVERIFIED] claim could not be confirmed from a good source. Use as a default, not as a law.

Worked example used in every section: a 60 s silent, music-driven biography video (a person's life told in photos, documents, maps and archive clips) cut to a 120 BPM track. At 120 BPM: 1 beat = 0.5 s, 1 bar (4 beats) = 2 s, 4-bar phrase = 8 s, 8-bar = 16 s, 16-bar = 32 s, the whole video = 30 bars.

---

## 1. Priority order for every cut: Murch's Rule of Six

Rule. Judge every cut against six criteria, in this order of weight: Emotion 51%, Story 23%, Rhythm 10%, Eye-trace 7%, Two-dimensional plane of screen 5%, Three-dimensional space of action 4%. When two criteria conflict, give up the lowest one first ("sacrifice your way up, item by item, from the bottom"). Murch says the numbers are "slightly tongue-in-cheek, but not completely". Emotion is worth more than the other five together. Getting the higher items right hides errors in the lower ones, but not the other way round.

Agent translation:
- A cut that lands off the beat but carries the right feeling and story beat is better than an on-beat cut that does not. "Rhythm" here is only 10%.
- In a music-driven edit the music is the emotion carrier, so beat accuracy matters more than 10%. [DERIVED] Still, never keep a beat-perfect cut that shows the wrong image for the moment.
- Eye-trace (7%): the viewer's eyes land where the previous shot's interest point was. Keep the subject's focus point (face, headline word, route line) in roughly the same screen area across a cut.
- Planarity and 3D continuity (9% together) are the first things to break, for example when cutting between a map, a photo and a document.

Example (60 s bio): the shot of the subject's mother at second 28 is the emotional peak. Hold it two bars (4 s) even though a 1-bar rhythm is running, because emotion outranks rhythm.

Sources:
- Primary text of the book (PDF, Rule of Six chapter): https://stavry.github.io/docs/in-the-blink-of-an-eye.pdf [PRIMARY]
- Murch quoted in Koppelman excerpt (LA Times): https://latimes.com/archives/la-xpm-2004-oct-03-ca-koppelman3-story.html [PRIMARY]
- Explainer: https://studiobinder.com/blog/walter-murch-rule-of-six [SECONDARY]

---

## 2. Blink theory: where inside a moment the cut goes

Rule. Cut where a thought ends, the way people blink where a thought ends. Murch: we blink "to separate and punctuate" an idea; a cut says "I am going to bring this idea to an end and start something new". He found his edit points matched actor Gene Hackman's eye blinks. Two further points from the text:
- "The cut by itself does not create the blink moment - the tail does not wag the dog." The viewer must already have taken the idea in before the cut. Do not cut before the information of a shot has landed (a face has been read, a caption read, a date registered).
- If the cut is well placed, "the more extreme the visual discontinuity - from dark interior to bright exterior - the more thorough the effect of punctuation". So big visual change = strong full stop. Small change = comma.
- Precision matters. Murch trims in single frames and says he must be able to hit the same frame repeatedly at 24 fps; a 6-frame trim is a quarter second (LA Times excerpt).

Agent translation:
- Map "big stops" (large change of subject, colour, scale, era) to phrase boundaries (the downbeat that starts a new 4, 8 or 16-bar block). Map "commas" (same subject, slight angle or scale change) to mid-phrase beats.
- Minimum dwell: let each shot finish its information before the cut. Reading time for any text in the shot, plus about 0.5 s. [DERIVED, see section 12]

Example (60 s bio): a cut from the grey 1950s childhood photo to the saturated colour present-day portrait is a "full stop". Put it exactly on the downbeat of bar 9 (16 s), not on a random beat.

Sources:
- https://stavry.github.io/docs/in-the-blink-of-an-eye.pdf (chapters "Why do cuts work?" and "Don't worry, it's only a movie") [PRIMARY]
- https://latimes.com/archives/la-xpm-2004-oct-03-ca-koppelman3-story.html [PRIMARY, quotes the book and describes his frame trimming]

---

## 3. Cut-to-cut grammar: cutting on action, match cuts, jump cuts

3a. Displacement rule (Murch). A cut works when the change between shots is either small enough to read as motion (within a shot) or big enough to read as a new context. A change that is "neither subtle nor total" produces a jump. His example: master shot cut to a slightly tighter shot of the same figure. The film-school version is the 30-degree rule: change camera position by at least 30 degrees, or change the shot size clearly (medium to close-up), between consecutive shots of the same subject.
- Agent rule: when two consecutive clips show the same subject, change the shot size by at least one full step (wide / medium / close) or the angle by 30 degrees or more. For stills, apply this to crop and scale. If they cannot differ enough, either make it a deliberate jump cut (rhythmic, beat-synced, repeated) or put a different subject between them.

3b. Jump cut. Removes time from one continuous shot with the same camera relationship. Violates classical continuity but "adds a sense of speed". Fine in beat-driven edits if it is repeated and on beat (so it reads as style, not an error).

3c. Cutting on action / match on action. Cut in the middle of a movement, with the movement continuing in the same screen direction in the next shot. Hides the cut because the eye follows the motion. (The Wikipedia page for "Match on action" was not retrievable; the principle is described under match cut as "the ubiquitous use of match on action".)
- Agent rule: when cutting between two moving elements (pan, zoom, a hand, a turning head, a moving route line), cut while the motion is at mid-speed and keep direction (left-to-right stays left-to-right). Zoom-in outgoing + zoom-in incoming feels continuous.

3d. Match cut / graphic match. Joins two shots by matching shape, colour, position or motion. Often used across time or place to make a comparison (2001 bone to satellite). Needs the matching element in the same screen position in both frames.
- Agent rule: a graphic match is the best transition for time jumps in a biography. Align the matching element's centre within about 5% of frame width, same scale, then cut (no dissolve).

Example (60 s bio): the young subject's raised hand holding a cup (photo A) cut on the downbeat to the older subject's hand holding the same cup in a matching crop (photo B). Both hands in the same position and scale.

Sources:
- Murch displacement text: https://stavry.github.io/docs/in-the-blink-of-an-eye.pdf [PRIMARY]
- Jump cut and 30-degree rule: https://en.wikipedia.org/wiki/Jump_cut [SECONDARY]
- Match cut and graphic match: https://en.wikipedia.org/wiki/Match_cut [SECONDARY]
- Continuity overview: https://adobe.com/creativecloud/video/hub/ideas/what-is-continuity-editing-in-film.html [SECONDARY, snippet only]

---

## 4. J-cuts and L-cuts (split edits) in a music-driven, no-narration edit

Rule. A J-cut starts the next shot's audio before its picture; an L-cut lets the outgoing shot's audio continue over the next picture. Wikipedia: split edits stop a conversation feeling like "a tennis match". CapCut guidance: for dialogue start with a 6-12 frame lead at 30 fps (0.2-0.4 s); for slower, cinematic voiceover 0.5-1 s. Hard cuts (same frame for picture and sound) are right for "punchy comedy edits, beat-matched social clips, or hard reveals".

Agent translation for silent music edits:
- The music is the continuous audio, so there is no split edit between shots. The split-edit idea moves to sound effects and ambience: start the sound of the next shot (paper rustle, crowd, wind, engine, a heartbeat) 6-12 frames (0.2-0.4 s) before its picture (J), or let the previous shot's sound tail over the next picture (L). [DERIVED adaptation]
- Keep split edits short. Soundstripe: they work best at "a few seconds or a few frames".
- Do not apply J/L to cuts that are the beat-hit moments; those stay hard cuts with the SFX exactly on the cut.

Example (60 s bio): at 22 s, the sound of a ship horn begins 0.3 s before the cut to the harbour photo, on the beat before the downbeat.

Sources:
- https://capcut.com/create/j-cuts-and-l-cuts-dialogue-edits [SECONDARY, vendor]
- https://en.wikipedia.org/wiki/Split_edit [SECONDARY]
- https://soundstripe.com/blogs/a-video-editors-guide-to-j-cuts-and-l-cuts [SECONDARY, snippet only]

---

## 5. Montage theory: Kuleshov, Eisenstein, cross-cutting, smash cuts

Kuleshov effect. Viewers derive more meaning from two shots joined than from either alone. The same neutral face intercut with soup, a coffin and a woman read as hunger, grief and desire. (No film of the original experiment is known to survive, so treat the details as folklore; the principle is well supported and used daily.)
- Agent rule: a portrait shot has no fixed meaning. The shot after it sets the feeling. In a biography, put the reaction/portrait shot after the event image, not before, so the face reads as responding.

Eisenstein's five methods of montage, ordered from simple to rich:
1. Metric: cut by absolute length, "no matter what is happening in the image", like musical beat structure.
2. Rhythmic: cut length also follows the movement inside the frame.
3. Tonal: cut by the emotional tone of the shots.
4. Overtonal / associational: metric plus rhythmic plus tonal together.
5. Intellectual: few images, rich in symbolic meaning; their collision creates an idea.
- Agent rule: a music-driven edit is metric montage by default (cuts on the grid). Raise quality by also making it rhythmic (cut when the movement peaks) and tonal (the picture colour/mood matches the music mood). Use the metric method alone only in the climax.

Cross-cutting. Alternating between two actions or places implies simultaneity or builds suspense; "increasing the rapidity between two different actions may add tension". Also compares two lines (rich vs poor in Griffith's film).
- Agent rule: in a biography, cross-cut two timelines (then / now, or two rivals) and shorten the alternation interval each round (for example 4, 2, 1 bars) to build tension.

Smash cut. Abrupt cut between very different scenes, often fast-paced to tranquil, for shock or comedy. Needs strong contrast on both sides.
- Agent rule: use at most one or two smash cuts in 60 s, at the biggest turn of the story. Pair with an audio drop-out (section 8).

Example (60 s bio): alternate a 1990s village photo and a 2020s city photo for four rounds (2 bars, 1 bar, 2 beats, 1 beat) to build into the drop.

Sources:
- https://en.wikipedia.org/wiki/Kuleshov_effect [SECONDARY]
- https://en.wikipedia.org/wiki/Soviet_montage_theory (metric, rhythmic, tonal, overtonal, intellectual) [SECONDARY]
- https://en.wikipedia.org/wiki/Cross-cutting [SECONDARY]
- https://en.wikipedia.org/wiki/Smash_cut [SECONDARY]

---

## 6. Pacing: shot length versus emotion

Facts.
- Feature films: average shot length (ASL) fell from about 10 s in the 1930s and 1940s to below 4 s after 2000 (160-film study). Fastest of the sample: Rocky IV at 2.2 s. https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803 [DATA]
- Bordwell: recent range 4-6 s ASL versus 8-11 s before 1960. https://cinemetrics.uchicago.edu/article/5dcb488e-0f5c-4a5c-824b-a052518861ba [PRIMARY]
- Follows (8,770 films): about 10 s in the 1950s, a little over 4 s now; action/adventure about 3.5 s; drama, war and biography about 5 s. Quoted by https://sceneos.io/kb/average-shot-length [SECONDARY quoting DATA; the original Follows page was not opened]
- Hollywood trailers: a thesis measuring 130 trailers (1951-2015) reports ASL down to about 1.37 s since the 2000s. https://academia.edu/41161911/EXAMINATION_OF_THE_HOLLYWOOD_MOVIE_TRAILERS_EDITING_PATTERN_EVOLUTION_OVER_TIME_BY_USING_THE_QUANTITATIVE_APPROACH_OF_STATISTICAL_STYLISTIC_ANALYSIS_Thesis_Approvals [SECONDARY, unreviewed thesis]
- Murch on small screens: television/commercials "have to make things collide within that tiny frame in order to catch your attention", hence quick cuts; a big dark theatre allows slower pacing. Phone screens are the extreme small case. https://stavry.github.io/docs/in-the-blink-of-an-eye.pdf [PRIMARY]
- Averages mislead: a few very long shots inflate the mean, so most shots are below average (Cinemetrics statistics note). Use the median and the distribution. https://cinemetrics.uchicago.edu/article/2732e556-9e15-4d0b-b864-e08625fb6acf [PRIMARY, snippet]

Rules.
- Accelerating cuts build tension; long holds carry emotion and give relief. Murch: rhythm is the "interesting and right" moment, and shot length "depends on what the rhythms of the film have been up until then" (MovieMaker interview, search snippet: https://moviemaker.com/walter-murch-cutting-from-the-heart-3217 [SECONDARY]).
- Variation matters more than speed. Constant cut rate reads flat as the viewer adapts within seconds. [SECONDARY: https://beatmotion.io/blog/cut-music-video-to-the-beat]
- Instagram creator guidance: "Fast isn't the same as hooky. Too fast isn't catchable." https://creators.instagram.com/meta-creator-boost/hook-them-then-hook-them-again [PRIMARY]
- A brand-Reels dataset found pacing had "minimal impact" on retention overall, with slower pacing slightly better at 30 s (+7.8%). So there is no need to cut frantically. https://emplifi.io/resources/facebook-reels-data [DATA, Facebook brand Reels, correlational]

Target numbers for a 15-90 s silent music-driven short. [DERIVED from the above; not a platform rule]
- Whole-video average shot length (ASL): 2-3 s. Calm sections 3-4 s (1-2 bars at 120 BPM). Build sections 1-2 s. Climax 0.5-1 s (1 beat to 2 beats), only in bursts of 4-8 beats.
- 60 s video: about 20-28 shots. Use median, not mean, to check pace.
- Shortest allowed shot that carries information: 0.5 s. Shots shorter than that are only flashes in a run of 3-4. [UNVERIFIED heuristic]
- Longest allowed shot without a visible change (cut, camera move, text beat, scale change): 4 s. [UNVERIFIED heuristic, see section 11]

Example (60 s bio): calm childhood section 3.5 s per shot (about 1.75 bars; snap to 2 bars = 4 s), adult-career build 1.5 s, climax 0.5-1 s, final portrait 4 s hold.

---

## 7. Cutting to music: the beat and bar grid

Rule set.
- Get the true BPM first and compute seconds per beat = 60 / BPM, seconds per bar = 4 x that. Detectors often report double or half tempo (170 for something that feels like 85); sanity check. https://beatmotion.io/blog/cut-music-video-to-the-beat [SECONDARY]
- Anchor the grid on the first real downbeat found by ear or onset analysis; every later marker inherits that error. Some tracks start with a pickup note or silence, so do not trust the file start. [SECONDARY, same source]
- Cut on bars, not every beat. Starting points: 4 bars per shot for verses and calm sections; 2 bars for pre-chorus or rising energy; 1 bar for chorus or drop; half a bar or less only in bursts of 4-8 beats. [SECONDARY, same source] A cut on every beat "reads as a slideshow". Three cuts at the same interval in a row is the maximum before you vary it; snap to the downbeat and not to hi-hats. [SECONDARY, https://superduperai.co/library/beat-sync-cut-not-every-beat/ , which itself states "Unverified: written from the technique, not yet run end to end"]
- Cut on downbeats for big changes and on beats 2 and 4 for small ones; hold a shot that shows something important. (search snippet, page not opened) [SECONDARY] https://musicminutes.co/blog/sick-of-slow-edits-edit-a-music-video-to-the-beat-so-it-loops
- Phrase structure: most songs are built from 4 or 8-bar groups; align section changes to phrase starts (bar 1, 5, 9, 17 ...). [SECONDARY snippet: YouTube short found by search, https://www.youtube.com/shorts/Z2SAswjlImY ; musical convention is widely accepted but I did not find an academic source]
- Let a fill run through; cut on the downbeat that follows the fill. Cutting during the fill throws away the anticipation. [SECONDARY, beatmotion]
- Movement inside a shot can carry the beat (hand hits a table, head turns, light switches on) on a downbeat without any cut. [SECONDARY, beatmotion]
- Break the grid for a lyric that lands between beats ("words beat bars"), for rubato or beatless intros (cut on phrasing instead), and for a shot that is better slightly longer. [SECONDARY, beatmotion]
- Vary the cut interval at section boundaries; the variation is what makes energy. [SECONDARY, beatmotion]
- Sync tolerance: place a cut exactly on the beat or 1-2 frames before it (never after), because a late cut feels like a miss. [UNVERIFIED practitioner heuristic]
- Eisenstein called metric montage cutting by fixed length "like beat structures in music" (see section 5), so the grid approach has a long theoretical pedigree. [SECONDARY]

Example (60 s bio, 120 BPM): markers every 2 s. Bars 2-9 (2-18 s) one cut every 1-2 bars; bars 10-19 (18-38 s) every bar then every half bar; stop-down at bar 20; bars 21-28 on the beat; bar 29-30 final hold.

---

## 8. The drop, silence and the energy curve

Rule. Match visual energy to the music's energy curve: calm in verses, building through pre-chorus, hardest cut on the drop, and relief after. Tension needs contrast, so make the moment before the hit quieter.
- "The drop gets the hardest cut in the video. Everything before it should be slightly longer than it needs to be, so the change feels earned." [SECONDARY, https://beatmotion.io/blog/cut-music-video-to-the-beat]
- Accelerating the cuts into a drop and holding shots in a quiet bridge makes the video "breathe with the song" [SECONDARY, https://adobevideoworld.com/music-video-editing, snippet].
- Silence as weapon: "The braam feels huge because the half second before it was almost silent. Build dynamics, not constant level." [SECONDARY, https://cinematicsfx.com/guides/how-to-sound-design-a-movie-trailer] A trailer composer's breakdown of the Secret Invasion trailer notes a "breath of silence" after each braam and says leaving quiet moments makes the loud ones louder. [SECONDARY, https://richardpryn.com/secret-invasion-trailer-music-breakdown]
- Murch's Law of Two-and-a-Half: the mind can follow about two and a half layers of same-kind sound at once; at three, it fuses into one mass ("many"). Sounds of different "colour" allow more. [PRIMARY, https://rompusnetwork.org/portfolio/dense_clarity_by_walter_murch.pdf (his essay "Dense Clarity - Clear Density")] Agent rule: in the SFX bed under a music track, no more than 2 simultaneous same-kind effects (for example 2 whooshes or 2 hits) plus a partial third; the music is the main layer.
- SFX that lead into a cut should end on the incoming frame (a transition sound "belongs to the moment it points at"). Slow-attack sounds are placed so the peak, not the start, lands on the cut. [SECONDARY, cinematicsfx]
- Trailer practice puts the final hit on a beat so editors can line cuts to it. [SECONDARY, https://motifkit.com/how-to-write-a-trailer-cue-for-tv]
- Delivery loudness for social: integrated about -14 LUFS with at least 1 dB true-peak headroom (cinematicsfx). [SECONDARY, platform loudness targets vary; the local sound-effects skill uses -16 LUFS, check which is wanted]

Agent translation:
- Find the track's strongest energy jump by analysing the loudness envelope (RMS) or spectral flux; call it the drop. Plan the biggest visual change (scale jump, colour change, smash cut, hero image) on that downbeat.
- Create a 1-beat to 1-bar "stop-down" (music dropout or only a low pulse) right before the drop, with a held still frame. Only if the track has such a break or you can duck the music, never cut the audio mid-phrase without a fade of at least 1-2 frames. [DERIVED]
- Do not put a hard cut on every riser peak; reserve it for the drop.

Example (60 s bio): at 40 s the track breaks into a one-bar riser; hold the portrait of the subject at age 20 (frozen) for that bar, then on the drop at 42 s cut to the wide present-day shot with a 1.15x scale punch and an impact SFX.

---

## 9. Three-act structure for a trailer-style music edit

Facts.
- Trailer music is built as setup / build / button (three acts), with a stop-down before the final act. Act 1 is the quietest (pulse, drone, sparse hits); Act 2 adds layers and speeds up the cuts; stop-down is a bar or two of silence or a single sound, often for one line of dialogue or a black screen; Act 3 is the full barrage; a short tag/button lands the title or logo. [SECONDARY, https://motifkit.com/how-to-write-a-trailer-cue-for-tv and https://cinematicsfx.com/guides/how-to-sound-design-a-movie-trailer]
- One trailer breakdown (Secret Invasion, 1 min 54 s): acts of about 36, 24 and 29 s, with 4-6 s breaks, plus a 9 s sting. Roughly thirds. [SECONDARY, https://richardpryn.com/secret-invasion-trailer-music-breakdown] Average trailer length in a large sample: 114.2 s. [SECONDARY, https://stephenfollows.com/p/long-average-movie-trailer]
- Trailer cues are typically 100-130 BPM with half-time drums, so the music feels big while the cuts are fast. [SECONDARY, motifkit]
- Stinger / tail: a short musical hit over the final title.

Template for a 60 s music-driven biography video at 120 BPM. [DERIVED from the above; proportions are an assumption, not a measured standard]
- 0-2 s (bar 1): hook, the most striking image with text.
- Act 1, 2-20 s (bars 2-10): setup of the person's world; 1-2 bars per shot; sparse text. Lowest visual energy.
- Act 2, 20-38 s (bars 11-19): conflict/rise; cuts every 1 bar then 2 beats; add layers (scale pushes, overlapping text). Energy rises each phrase.
- Stop-down, 38-40 s (bar 20): freeze or hold; music dropout or low pulse.
- Act 3, 40-56 s (bars 21-28): payoff; drop on the downbeat at 40 s; cuts on the beat; hero images; climax.
- Button, 56-60 s (bars 29-30): the final portrait or name card, held 2-4 s, final hit on the downbeat of bar 29, tail rings out.

For 15-30 s videos: compress to hook (1-2 s), one build, one drop, button. For 90 s: lengthen each act, keep the stop-down.

---

## 10. Hooks: the first 1-3 seconds

Platform guidance and data.
- Instagram (official creator pages): hook the audience in the first three seconds; a hook "isn't a sentence - it's the first thing that happens"; types are visual (start mid-action, or show something that contradicts what is said), sound, cut (trim dead air, "every cut resets attention"), and text; combining them is often strongest. https://creators.instagram.com/meta-creator-boost/hook-them-in-3-seconds and https://creators.instagram.com/meta-creator-boost/hook-them-then-hook-them-again [PRIMARY]
- Instagram reports a skip rate (share of viewers who leave in the first 3 s) and a retention chart in Reels Insights (reported by SocialPilot, https://socialpilot.co/strategy/how-to-go-viral-on-instagram [SECONDARY]; Mosseri says the first three seconds are "super important" and that text hooks which "set expectations" work well, https://instagram.com/reel/DA0ua3-yuDg?hl=en [PRIMARY, snippet]).
- TikTok (official ads best practices, updated June 2025): prioritise the hook in the first 6 s; state the content proposition in the first 3 s; use sound/music, vertical 9:16, min 720p; keep content inside the UI safe zone. https://ads.tiktok.com/resources/help/article/creative-best-practices [PRIMARY]
- YouTube Shorts (YouTube Help): the "Stayed to watch" metric is "the percentage of times viewers stayed to watch past the initial seconds of a Short"; it excludes loops. Creator guides call it the hook score and say the swipe decision is made in about 1-2 s (the 1-2 s figure is [SECONDARY], https://1of10.com/blog/youtube-shorts-analytics). https://support.google.com/youtube/answer/12220281?hl=en&co=GENIE.Platform%3DDesktop [PRIMARY]
- Facebook Reels, brand accounts (Emplifi, Mar 2026, correlational; sample size not stated on the page): a person visible for at least 1 s in the first 3 s gave +3.6% 3-second and +10.1% 10-second retention (but -2.4% at 30 s); human speech in the first 3 s gave +11.7% / +24.7% / +6.6% at 3 / 10 / 30 s versus music-only. https://emplifi.io/resources/facebook-reels-data [DATA]

For a silent music-driven video (no speech):
- You cannot use the speech lift, so the hook must be visual plus text plus a music hit. Frame 0 should already show the most striking image, never a black frame, logo or title card. [DERIVED]
- Open on the payoff or the question, then go back to the start of the story (a flash-forward). Instagram: "start mid-action, or show something that contradicts what you're saying". [PRIMARY]
- Put a face in the first 3 s if the story is about a person (Emplifi: +10.1% at 10 s). [DATA, correlational]
- State the proposition as on-screen text in the first 3 s (TikTok). [PRIMARY]
- Let the music "land a beat before" the first text/cut (Instagram: "Sound: let the music land a beat before you speak"). So the first music hit should land at 0.0-0.5 s. [PRIMARY]

Example (60 s bio): frame 0 shows the subject's face in close-up at the peak of their life, text "He walked 400 km to change one village" in the first second, music hit at 0.0 s; at 2 s the film jumps back to the childhood photo.

Unverified popular numbers (do not hard-code): "65% of users decide in the first 3 seconds" (edicionvideopro.com), "pattern interrupt must hit in the first 0.8 s" (vidcognition.com), "aim for 60%+ retention past 3 s on Reels" (captions.ai). I found no primary source for any of these.

---

## 11. Re-hooks and "pattern interrupts every 2-4 s"

What is known.
- Instagram says treat the hook as something you repeat: "Everyone obsesses over the first three seconds - then loses people at second twelve". Re-hooks: delayed text, a reveal, a change of angle, an on-screen question. [PRIMARY, https://creators.instagram.com/meta-creator-boost/hook-them-then-hook-them-again]
- TikTok says use transitions, stickers and graphics to retain engagement and view time. [PRIMARY, https://ads.tiktok.com/resources/help/article/creative-best-practices]
- The rule "a visual change every 2-4 seconds" appears widely in creator content but I found no platform source and no dataset. Merra, CapCut and Viral Roast blogs state it. The Emplifi data found pacing had minimal impact on retention. So treat 2-4 s as a safe default, not a law. [UNVERIFIED]

Agent rule. [DERIVED]
- Something must change visibly at least every 3-4 s. That change can be a cut, a camera push, a text beat, a colour change, a new overlay. For a 60 s video that is at least 15 change events, and about 20-28 cuts anyway (section 6).
- Place a re-hook at about 33% and 66% of the runtime (about 20 s and 40 s in a 60 s video): a reveal, a number, a question, a scale jump.
- Do not stack everything at once; keep the 2.5-layer limit (section 8) for sound and a similar limit of about 2-3 simultaneous moving things on screen. [DERIVED]

Example (60 s bio): re-hooks at 20 s (text "Then came 1971.") and at 40 s (the drop reveal of the final result).

---

## 12. On-screen text: size, length and timing

Facts.
- TikTok official: use captions or text overlays to provide context; the page recommends "5-10 words per second". That figure looks wrong for reading (see next line); I could not find an explanation. https://ads.tiktok.com/resources/help/article/creative-best-practices [PRIMARY, number suspicious]
- Netflix timed-text rules for subtitles: adult reading speed max 20 characters per second (children 17); minimum duration 5/6 s (20 frames at 24 fps, "or 4/5 sec" in the timing page); maximum 7 s per event; minimum 2-frame gap between subtitles; do not let titles hang past dialogue. https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide and https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines [PRIMARY]
- Netflix aligns text in/out with shot changes: where dialogue starts within half a second of a shot change, set the in-time on the shot change; avoid crossing shot changes needlessly. [PRIMARY, same timing page]
- In the Emplifi data, text overlays on music-backed Reels improved retention: +4% at 3 s, +6.6% at 10 s, +9.8% at 30 s (but slightly negative on speech-driven videos). This directly supports using text in silent music edits. https://emplifi.io/resources/facebook-reels-data [DATA]
- Font size: no platform specification found. Third-party guides agree on about 55-75 px (up to 100 px for single short lines) at 1080x1920, bold sans-serif, high contrast with outline or backing, one or two short lines. https://blitzcutai.com/blog/best-caption-size-tiktok-2026 , https://rendercut.io/best-fonts-for-video-captions-on-mobile , https://cutscore.io/blog/best-caption-font-size [SECONDARY]. An accessibility source suggests 40-60 px on 1080p-class video: https://legibility.info/rules-for-text-in-videos [SECONDARY]

Rules. [DERIVED from the above]
- Text length: keep each text card to 3-7 words, 2 lines at most.
- Reading speed: 15-17 characters per second for phone viewing (a little under Netflix adult 20 cps, because scrolling viewers are distracted). Display time = max(1.0 s, 0.4 s + characters / 16). Example: "He walked 400 km to change one village" is 38 characters, so 0.4 + 2.4 = 2.8 s.
- Never shorter than 0.83 s (20 frames at 24 fps; 25 frames at 30 fps). Flash text (1 word on a beat) may be 0.5 s but only as part of a run.
- Sync text-in to a beat or to the shot cut (within 2 frames), not between beats. Text-out on the next beat or the cut.
- Font size at 1080x1920: 64-80 px cap-to-cap body, 100-140 px for one-word hits. White with 6-8 px dark outline or a semi-opaque backing. [UNVERIFIED sizes, based on third-party guides only]
- Do not place text over faces; do not make text cross a shot change unless the meaning continues.

Example (60 s bio): the hook text appears at 0.0 s, stays 2.8 s, goes out on the beat at 3.0 s (beat 7 of the track).

---

## 13. Safe zones (TikTok, Reels, Shorts)

Official or near-official figures.
- Meta (Instagram Stories/Reels and Facebook Reels ads guide): leave roughly 14% at the top, 35% at the bottom and 6% on each side free of text, logos and key elements. On 1080x1920 that is about 269 px top, 672 px bottom, 65 px each side. https://www.facebook.com/business/ads-guide/update/image/instagram-story [PRIMARY]; pixel conversion by https://adkit.so/tools/safe-zones/meta [SECONDARY]
- TikTok publishes safe-zone templates for ads (TopView page: "key elements such as text and logos" must be inside the safe zone; the size depends on caption length and add-ons; "the longer the caption, the smaller the safe zone"). https://ads.tiktok.com/resources/help/article/tiktok-reservation-topview [PRIMARY]. Pixel figures for in-feed ads from third parties: about 130 px top, 484 px bottom, 44 px left, 140 px right. https://sprites.ai/ad-specs/tiktok/safe-zone [SECONDARY]. For organic posts, a measurement site reports about 200 px top, 334 px bottom, 86 px left, 140 px right. https://adchecklab.com/articles/tiktok-safe-zone-dimensions-2026 [SECONDARY, measured, not official]
- Instagram's own Reels size posts show 250 px at the top and 250-350 px at the bottom (instagram.com posts found by search, not opened). [SECONDARY]
- YouTube Shorts: I did not find an official pixel spec; third-party guides vary. [UNVERIFIED]

Universal rule (take the strictest edge of each). [DERIVED]
- On a 1080x1920 canvas, keep all text, logos, faces' key features and critical graphics inside x = 80 to 940 and y = 270 to 1250 (a box of 860 x 980 px). Most generous variant for pure visuals: keep the main subject inside x = 65 to 940, y = 200 to 1400, and let background fill the rest.
- Reserve the right-hand 140 px column for the platform's like/share buttons, even for visuals that matter.
- The caption area at the bottom (up to 672 px on Meta) covers text; do not place the lower-third there.
- Verify with a safe-zone overlay render before delivering.

Example (60 s bio): the name card sits at y = 700-900, centred, inside x = 80 to 940, which clears all of the above.

---

## 14. Loopable endings

Facts.
- Emplifi: for micro-length videos up to 7 s, seamless loops raised replay rate by 18.7%, reach by 23.6% and engagement by 16.1%; "looping becomes less effective as video length increases" because few viewers reach the loop point. Replay rates were also 11.9% higher for music-only videos. https://emplifi.io/resources/facebook-reels-data [DATA, Facebook, correlational]
- YouTube Help: "Stayed to watch" does not include loops, and Shorts views now count each start or replay (YouTube update video, Mar 2025). https://support.google.com/youtube/answer/12220281?hl=en&co=GENIE.Platform%3DDesktop [PRIMARY]; the Mar 2025 change is from a search snippet, https://youtube.com/watch?v=-QM6O4yPfrI [SECONDARY, not opened]
- Technique: make the last frame flow into the first (matching position, scale, light); choose cyclic motion; overlap or dissolve the last 2-4 frames into the first frames if a perfect match is impossible; hide the seam with a flash, whip or light change. Most successful loops are 6-15 s. https://domer.io/blog/seamless-short-form-video-loop-guide [SECONDARY; its "65% vs 250%" completion numbers are illustrative, not data]

Agent rule. [DERIVED]
- For videos up to 15 s: build a true seamless loop (the last image is the first image or its graphic match, the last musical bar resolves into the first).
- For 30-90 s: a literal loop rarely pays off (viewers rarely reach the end). Do a "soft loop" instead: the final shot echoes the first frame (same composition or the same line of text) and the final musical hit sits on a beat that also works as the downbeat of bar 1. Keep the track's last note short and dry (no long reverb tail) so the restart is not jarring.
- Never end on a fade to black or a "thanks for watching" card for short-form; end on an image that invites a replay.

Example (60 s bio): the video opens on the subject's face at the peak of life and ends on the same framing of the subject in old age; the final bar's last beat is the pickup into bar 1.

---

## 15. First frame, cover and thumbnail

Facts.
- Frame 0 is what the viewer sees as the video loads in the feed; a hook must be visible on the first frame (Instagram: the hook is "the first thing that happens"). [PRIMARY, creators.instagram.com pages above]
- The profile grid shows a centre crop: Instagram moved its grid to a 3:4 preview (1080x1440 at full width); that crops 240 px off the top and 240 px off the bottom of a 1080x1920 cover. https://www.instagram.com/reel/DFMEQgVS3gK/?hl=en (search snippet) and https://gradiently.design/guide/instagram-reel-cover-size [SECONDARY]. TikTok profile grid crops to about 3:4 as well according to some sources, and to a 1:1 square (top and bottom 420 px cut) according to others, so I could not confirm TikTok's crop. https://thumbcrafted.com/guide/tiktok-cover-size vs https://socialrails.com/sizes/tiktok/thumbnail [SECONDARY, conflicting]
- Both platforms let you pick the cover frame from the video or upload an image. [SECONDARY, various]

Rule. [DERIVED]
- Frame 0 must already be a strong, readable image (no black, no fade-in, no logo). Fade-ins waste the one frame the algorithm and the viewer see first.
- Choose a cover frame (or export the custom cover) whose key content sits in the centre 1080 x 1080 band, y = 420 to 1500, which survives both the 3:4 and 1:1 grid crops, and also inside the main safe box (section 13).
- Use the same image or a deliberate variant for frame 0 and the cover so the hook is consistent.

Example (60 s bio): frame 0 = cover = the subject's close-up face with the first text line centred at y = 800.

---

## 16. Transitions: story-serving versus gimmick

Facts.
- About 99% of shot transitions in popular film since the 1970s are plain cuts; dissolves and fades were found "largely unnecessary" as structure cues. [DATA, https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803]
- Conventional meanings: a dissolve suggests passage of time or a link between two images; fade to black means the end of a section or a bigger time jump; a wipe is a stylistic device that signals place/time change in some genres. https://www.indepthcine.com/videos/editing-transitions , https://hsmuniversity.org/us/course/film-220-film-editing/lesson-3-cuts-transitions-and-timecode [SECONDARY]; academic work says dissolves "change time, place, pace, or mood" (https://journals.sagepub.com/doi/10.2190/em.29.2.b, snippet) [SECONDARY]
- Murch: the more extreme the visual discontinuity at a well-placed cut, the stronger the punctuation. So the cut itself is the main tool; effects add nothing unless they carry meaning. [PRIMARY]
- Smash cut and match cut are story-driven (section 3 and 5). A flame wipe "just says look at me" (a Reddit editor's opinion, https://www.reddit.com/r/editors/comments/1eilzc5/why_did_these_filmmakers_choose_to_use_this_style/ [SECONDARY]).
- TikTok's ad guide recommends using transitions, stickers and graphics to retain engagement, so they are allowed when they add something. [PRIMARY]

Rules. [DERIVED]
- Default transition: the hard cut on the beat. At least 80% of cuts in a 60 s video are hard cuts.
- Every non-cut transition needs a stated job: time jump (dissolve, 4-8 frames or one beat), section end (fade to black, only once and at the end), continuity of motion (whip, zoom-through, motion-matched push), or graphic match.
- Use at most 3 different transition types in one video. No random transitions library cycling. Never use cube spins, page peels, glitch packs or spin wipes unless the content is about them.
- A transition longer than one beat (0.5 s at 120 BPM) eats the beat grid; keep every transition at 1 beat or less except dissolves of 1-2 beats at the quiet start of Act 1.
- For velocity-matched seams (zoom-through, cut-the-curve, rack-focus), use the local `cut-the-curve` skill as the implementation reference.

Example (60 s bio): hard cuts everywhere; one 2-beat dissolve for "twenty years later" at 18 s; one fade to black at 60 s only if the video is not meant to loop.

---

## 17. Disagreements and gaps (read before trusting any number)

- The 51/23/10/7/5/4 numbers come straight from Murch's book and are confirmed in the primary text. He calls them "slightly tongue-in-cheek".
- "Pattern interrupt every 2-4 s", "65% decide in 3 s", "0.8 s pattern interrupt" have no primary source. The only dataset I found on pacing (Emplifi, Facebook brand Reels) shows pacing mattered little. Treat as heuristics.
- TikTok's "5-10 words per second" caption guidance conflicts with every reading-speed standard I found (Netflix 20 characters per second, about 3-4 words per second). Do not follow it.
- Safe-zone pixel numbers for TikTok are third-party; Meta's 14/35/6 is official. YouTube Shorts has no official numbers found.
- TikTok profile grid crop is reported as both 3:4 and 1:1.
- The trailer ASL of 1.37 s comes from an unreviewed thesis.
- Emplifi is Facebook Reels and brand accounts, not TikTok or Instagram creators, and is correlational.
- Beat-grid advice (4/2/1 bar density, "snap to downbeats") comes from practitioner blogs. The Eisenstein metric-montage idea and trailer structure support it, but I did not find an experiment testing it.
- I could not open the Match on action Wikipedia page; match on action is described through match cut sources.

---

## Checklist: 24 testable rules for an edit

Hook and structure
1. Frame 0 shows the strongest image of the video: not black, not a logo, not a fade-in. (test: grab frame 0, check it is not near-black; mean luma > 25 of 255)
2. A hook text or visual statement is on screen by 1.0 s, and the first music hit lands within 0.0-0.5 s.
3. If the video is about a person, a face is visible for at least 1 s inside the first 3 s.
4. The first 3 s contain at least one visible change (cut, push, text change). No static shot over 3 s at the start.
5. The video has the shape hook (0-2 s), setup, build, one stop-down of 0.5-2 s before the final act, drop/payoff, button (2-4 s final hold). For 60 s: acts roughly 2-20, 20-38, 40-56 s.
6. Re-hooks occur at about 33% and 66% of the runtime (a reveal, number, question or scale jump).

Cutting and rhythm
7. Every cut lands on a grid marker (a beat) or at most 2 frames before it; none lands after the beat. At least 70% of cuts are on a downbeat (beat 1 of a bar).
8. Not every beat has a cut: the median shot is at least 1 bar (4 beats) in calm sections, 2 beats in builds, and 1 beat only in bursts of 4-8 beats.
9. No more than 3 consecutive shots with the same duration; the cut interval changes at each section boundary.
10. Median shot length is 2-3 s (range 0.5-4 s), with at least 20% of shots at 1 s or shorter in the climax and at least 15% at 3 s or longer.
11. No shot is shorter than 0.5 s except in a flash run of 3-4 shots, once per video.
12. Big visual changes (new era, colour, subject) happen only on phrase boundaries (bar 1, 5, 9, 17 ...); small changes happen mid-phrase.
13. The emotional peak shot is held for at least 2 bars (4 s at 120 BPM) even if the surrounding rhythm is faster.
14. Consecutive shots of the same subject differ by at least one shot-size step or 30 degrees (or the crop/scale differs by at least 25%), otherwise it is marked as a deliberate jump cut.
15. Where two moving elements are cut together, the motion direction is preserved and the cut is placed at mid-motion.

Drop, sound and transitions
16. The strongest visual change (hero image, scale jump, smash cut) is on the drop downbeat, and the 1-4 beats before it are quieter or held.
17. At most 2 same-kind sound effects play at once (plus the music); each transition SFX peaks on the cut frame (within 1-2 frames).
18. At least 80% of transitions are hard cuts; at most 3 transition types are used; every non-cut transition has a stated purpose (time jump, section end, graphic match, motion match).
19. No transition lasts longer than 1 beat, except dissolves at the quiet start of Act 1 (up to 2 beats).

Text, safe zones, ending
20. Every text card has 3-7 words, lasts max(1.0 s, 0.4 s + characters / 16), starts and ends on a beat or a cut (within 2 frames), and is never shorter than 0.83 s except flash words in a run.
21. All text and logos are inside x = 80-940, y = 270-1250 (1080x1920); nothing important is in the right 140 px column or in the bottom 670 px.
22. Text is bold sans-serif, at least 64 px, white with a dark outline or backing, and in at most 2 lines. (sizes are [UNVERIFIED] third-party figures)
23. The cover frame/export keeps key content in y = 420-1500 (centre square), and frame 0 matches the cover.
24. The ending echoes the opening (same composition or line) and ends on an image, not black; for videos of 15 s or less, the last frame is a seamless match to frame 0. The audio ends dry (no long tail) so a replay does not jar.

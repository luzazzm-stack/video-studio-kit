# Story structure and narrative for short films, short-form video and short biographical documentaries

Research date: 2026-11-15. Built for an AI video agent, so everything is a rule, a template, or a number.

## How to read this file

- Every section has: the source, the concrete rule, a template, and a 1-line example for a 60 s biography video.
- Verification tags: [V] = I read the page myself and the claim is on it. [S] = only a search snippet or a secondary summary (blog, reading notes); treat as likely but unconfirmed. [U] = I could not verify; included only as a flagged heuristic.
- The 60 s examples all use ONE subject so you can compare frameworks: Mary Anning (Lyme Regis fossil collector, 1799-1847). The biographical facts in the examples come from my general knowledge, not from a source I checked. They are illustrations of structure. Fact-check any real subject before publishing.
- Narration speed assumption [U, my own number]: about 2.3-2.7 spoken words per second, so 60 s is roughly 140-160 words. Use your TTS engine's real rate when you have it.

---

## 0. Master template for a 60 s biography (synthesis of everything below)

This is my synthesis, not a quote from any one source. Percentages come from Save the Cat (section 2) scaled to 60 s; the hook window comes from the platform sources in section 11.

| Time (s) | % | Beat | What happens on screen and in the VO | Framework it comes from |
|---|---|---|---|---|
| 0-3 | 0-5% | HOOK | Show the turning-point image or a paradox. At most 12 spoken words. Visual change in the first second. | Meta/TikTok/YouTube hook data (s11), Pixar rule 7 (ending first) |
| 3-8 | 5-13% | YOU / "Once upon a time" + WANT | One concrete trait, one ordinary-world detail, one want. | Story Spine, Harmon "You/Need", Save the Cat "Set-Up" |
| 6-9 | 10-15% | INCITING INCIDENT | Something breaks the balance and forces action. | McKee, Save the Cat Catalyst (p.12/110 = 11% = 6.6 s) |
| 9-30 | 15-50% | PROGRESSIVE COMPLICATIONS (2-3 turns) | Each turn is joined by BUT or THEREFORE, never "and then". Each turn costs more than the last. | Parker/Stone, McKee, Story Spine |
| 28-32 | ~50% | MIDPOINT REVERSAL | False victory or stakes shift. Save the Cat Midpoint = 50% = 30 s. | Save the Cat |
| 32-42 | 53-70% | ALL IS LOST / CRISIS | A real loss plus a forced choice. Save the Cat "All Is Lost" = 68% = 41 s. | Save the Cat, McKee Crisis |
| 42-52 | 70-87% | CLIMAX: the choice made visible as an action | The subject acts; the audience sees the change. | McKee, Harmon "Take" |
| 52-60 | 87-100% | RESOLUTION + PAYOFF OF THE HOOK + loop line | Answer the hook question, mirror the opening image, last line can feed back into the first frame. | Save the Cat Final Image, McKee Key Image, loops (s11) |

Scaling: for 15 s use only Hook (0-2 s) + one BUT + one THEREFORE + payoff (the ABT in section 6). For 90 s keep the same percentages (midpoint 45 s, All Is Lost 61 s) and add one extra complication turn.

---

## 1. Robert McKee, "Story": inciting incident, the gap, value shifts per scene

Source: Derek Sivers' reading notes quoting the book, https://sive.rs/book/Story [V for the quotes on that page; I did not read the book itself, so page-level fidelity is [S]]. Also McKee gap summaries at https://leeallenhoward.com/2011/07/04/scene-structure-understanding-turning-points [S].

What the source says (quotes from the notes):
- "A story is a design in five parts: 1. Inciting Incident 2. Progressive Complications 3. Crisis 4. Climax 5. Resolution."
- Inciting incident: "an event occurs that radically upsets" the balance of life; the protagonist then conceives an Object of Desire and pursues it.
- The gap: the character takes "a minimum, conservative action" expecting a good response, but the world pushes back, "cracking open the Gap between expectation and result." After the gap opens "Minimal efforts won't work."
- Value shift per scene: ask "What value is at stake... How is that value charged at the top of the scene? Positive? Negative?" Then check the close of the scene. "If the answer you write down at the end of the scene is the same note you made at the opening... Why is this scene in my script?"
- "If exposition is a scene's sole justification, trash it."
- Stakes: "What's the worst thing that will happen to the protagonist if he does not achieve his desire? Life would go back to normal? This story is not worth telling."
- Character is choice under pressure: "True character can only be expressed through choice in dilemma." "Traits are characterization, but are not character."
- Endings: "inevitable and unexpected"; "Save the best for last"; one Key Image that "sums up and concentrates all meaning and emotion."
- Select, do not list: "Select only a few moments but give us a lifetime." "The weakest possible excuse to include anything in a story is: 'But it actually happened.'"

Concrete rules for the agent:
1. Every beat/scene gets a value tag (e.g. safe to endangered, ignored to recognised) at its start and end. If start = end, cut or merge the beat. In a 60 s video this means 5-7 beats, each with a visible change.
2. Each complication must show a gap: character does the obvious thing, the world answers differently or harder than expected. Write it as "expected X, got Y".
3. The inciting incident must arrive early. For 60 s: by second 6-10 (11% scaled from Save the Cat, section 2). Anything before it is the hook plus minimum setup.
4. Delete any fact whose only job is "it happened" if it does not change a value.

60 s example (Anning): beat 1 value = "poor but hopeful" (+/-), incident = father dies in debt and the family sells fossils to eat; expectation = a small sale pays rent, result = the one fossil nobody believes a child found.

---

## 2. Blake Snyder, Save the Cat beat sheet

Source: https://filmdaft.com/save-the-cat-beat-sheet [V for what the page says; it is a secondary summary of Snyder's book; Snyder's own page numbers are [S]]. Page targets assume a 110-page script, converted by the page into percentages.

Beats, page, percentage (as listed on that page): Opening Image p1 (1%); Theme Stated p5 (5%); Set-Up p1-10; Catalyst p12 (about 11%); Debate p12-25; Break Into Two p25 (about 23%); B Story p30 (about 27%); Fun and Games p30-55; Midpoint p55 (50%); Bad Guys Close In p55-75; All Is Lost p75 (about 68%); Dark Night of the Soul p75-85; Break Into Three p85 (about 77%); Finale p85-110; Final Image p110 (100%).

The "save the cat" moment: an early small act where the hero does something kind or relatable so we like them even if flawed (same page).

Conversion for runtime T seconds: beat time = percentage x T.

| Beat | 15 s | 60 s | 90 s |
|---|---|---|---|
| Opening Image | 0 | 0 | 0 |
| Catalyst (11%) | 1.7 | 6.6 | 9.9 |
| Break Into Two (23%) | 3.5 | 13.8 | 20.7 |
| Midpoint (50%) | 7.5 | 30 | 45 |
| All Is Lost (68%) | 10.2 | 40.8 | 61.2 |
| Break Into Three (77%) | 11.6 | 46.2 | 69.3 |
| Final Image (100%) | 15 | 60 | 90 |

Rules:
1. Opening Image and Final Image must be a visible before/after pair (same framing or object, changed meaning). The page calls the Final Image "a closing snapshot that mirrors the opening".
2. Include one "save the cat" beat inside the first 10% for any flawed or distant historical figure: a small kind, funny or brave act (see section 9).
3. Diagnostics from the same page, usable as automated checks: (a) causality test: can you connect beats with "so / but"? (b) escalation test: do stakes rise about every 10-15 pages (about 10-14% of runtime, i.e. every 6-8 s in a 60 s video)? (c) theme test: does the secondary thread teach the ending?
4. Treat percentages as targets, not laws. The page itself warns that treating targets as rules creates "robotic pacing" and that critic Peter Suderman (Slate, 2013) called the sheet a minute-to-minute formula. Use it as a diagnostic after drafting.

60 s example (Anning): 0 s image of a child's hands on a cliff, wet rock; 6.6 s father dies (catalyst); 13.8 s she commits to fossil-hunting as a living; 30 s she finds the skeleton everybody called a crocodile (midpoint); 41 s the gentlemen publish her finds under their names (all is lost); 46 s she keeps digging anyway; 60 s the same cliff, now a plaque.

---

## 3. Dan Harmon's Story Circle (8 steps)

Sources: https://studiobinder.com/blog/dan-harmon-story-circle [V]; https://thebookdesigner.com/the-dan-harmon-story-circle [V]. Harmon's original Channel 101 write-up was not fetched [U].

The 8 steps: 1 You (a character in a zone of comfort), 2 Need (but they want something), 3 Go (they enter an unfamiliar situation), 4 Search (adapt to it), 5 Find (get what they wanted), 6 Take (pay a heavy price for it), 7 Return (then return to their familiar situation), 8 Change (having changed). Top half = ordinary world, bottom half = unfamiliar world. StudioBinder notes: "in a good story, the hero doesn't find what he needs. He might have found what he wanted, but it turns out he needs something else."

Timing for a 60 s video (my mapping, [U]): 1 You 0-5 s, 2 Need 5-10 s, 3 Go 10-15 s, 4 Search 15-30 s, 5 Find 30-35 s, 6 Take 35-45 s, 7 Return 45-52 s, 8 Change 52-60 s.

Rules:
1. Use the circle when the subject LEAVES something and COMES BACK different (explorers, scientists leaving a field, immigrants, athletes returning after injury). Step 6 (price) and step 8 (change) are mandatory: no price = shallow.
2. Step 5 must not fully answer step 2. Want is satisfied, need is not, or the reverse. That mismatch creates the ending.
3. "Return" is a place or a state the audience saw in steps 1-2, shown again. It is what makes the change visible.

60 s example (Anning): You, a poor carpenter's daughter on the cliffs; Need, money after father's death; Go, digs beyond the shoreline fossils everyone sold as curios; Search, years of tide-timed digging; Find, the first complete skeleton; Take, the experts take the credit; Return, back to her shop on the same street; Change, the shop sign now says she is the authority.

---

## 4. Pixar's 22 rules (Emma Coats) and the Story Spine

Sources: 22 rules (reposted from Emma Coats' tweets) https://www.aerogrammestudio.com/2013/03/07/pixars-22-rules-of-storytelling/ [V; the pixar.com/blog URL I tried returned 404, so I could not confirm an official Pixar page]. Story Spine origin and wording: NPR interview with Kenn Adams, https://npr.org/2026/06/23/nx-s1-5750619/meet-the-creator-of-the-story-spine-an-8-sentence-tool-to-create-and-analyze-stories [V]. Adams says it reached Pixar when Rebecca Stockley, who took his workshop, was hired to teach improv there. Credit therefore goes to Kenn Adams, not Pixar.

Story Spine (8 sentence starters, per NPR): Once upon a time... / Every day... / But one day... / Because of that... / Because of that... / Because of that... / Until finally... / And ever since then...

Pixar rules that translate to directly testable video rules:
- #4 the spine itself.
- #7 "Come up with your ending before you figure out your middle."
- #5 "Simplify. Focus. Combine characters. Hop over detours."
- #1 "You admire a character for trying more than for their successes." (show attempts and failures, not just results)
- #13 "Give your characters opinions. Passive/malleable... is poison to the audience."
- #16 "What are the stakes? Give us reason to root for the character. What happens if they don't succeed? Stack the odds against."
- #19 "Coincidences to get characters into trouble are great; coincidences to get them out of it are cheating."
- #22 "What's the essence of your story? Most economical telling of it?"
- #12 "Discount the 1st thing that comes to mind. And the 2nd, 3rd, 4th, 5th" (reject the first hook/angle you write)
- #6 "What is your character good at, comfortable with? Throw the polar opposite at them."

Template (60 s): 
- Once upon a time [subject + one trait] (0-5 s)
- Every day [routine that shows the want] (5-9 s)
- But one day [inciting incident] (9-14 s)
- Because of that [consequence 1] (14-24 s)
- Because of that [consequence 2] (24-34 s)
- Because of that [consequence 3 = crisis] (34-44 s)
- Until finally [climax action] (44-54 s)
- And ever since then [legacy / loop line] (54-60 s)
Timings are my allocation [U].

Rules:
1. Fill the spine in 8 sentences (max ~15 words each) BEFORE writing narration. Reject the script if any sentence is missing.
2. Write sentence 7-8 first (rule #7), then the hook from sentence 7's payoff.
3. Rule #19 check for biography: if a real-life luck/coincidence solves the problem, mark it as luck openly or cut it; if it creates the problem, it is fine.

60 s example: "Once upon a time a carpenter's daughter in Lyme Regis; every day she sold seashells to feed her family; but one day she dug up a skeleton nobody could name; because of that scientists came to her door; because of that they published her finds under their names; because of that she was shut out of their society; until finally she was recognised by her own work; and ever since then every museum fossil tells her name." (illustrative; fact-check)

---

## 5. Kishōtenketsu (4-part, conflict not required)

Sources: https://en.wikipedia.org/wiki/Kish%C5%8Dtenketsu [V]; Nintendo's use quoted in https://gamedeveloper.com/design/the-secret-to-i-mario-i-level-design [V: Koichi Hayashida describing Miyamoto's use of the four-panel structure].

Structure: Ki (introduction), Sho (development), Ten (twist or reversal; "deliberately holds back a major story element until the third of four acts, which often changes the genre"), Ketsu (resolution). Wikipedia: it "does not center on conflict" but "can and often do contain conflict" (example: Parasite). Hayashida (Nintendo): introduce a concept, develop it a little more, third step is "a change-up", fourth is the conclusion.

Timing for 60 s, 4 equal beats [my allocation, U]: Ki 0-15 s, Sho 15-30 s, Ten 30-45 s, Ketsu 45-60 s.

Rules:
1. Use Kishotenketsu when the subject has no obvious antagonist (a craftsperson, a building, a recipe, a tradition) or when the story is about a changed perspective.
2. Ki and Sho must be coherent and calm; the twist must RECONTEXTUALISE them, not just add an event. Test: after Ten, can a viewer re-read Ki/Sho differently?
3. Do not use But/Therefore across Ki to Sho; it is an elaboration step. Use But only at Ten.

60 s example (Anning): Ki, a girl sells shells on a beach; Sho, the shells are really ammonites and she learns to read the cliff layers; Ten, the "sea monster" bone she finds belongs to an animal no one has a name for; Ketsu, the cliff she sold shells on becomes the place science got a new chapter.

---

## 6. Trey Parker / Matt Stone "therefore / but" rule and Randy Olson's ABT

Sources: Parker/Stone NYU talk transcript, https://speakola.com/arts/matt-stone-trey-parker-nyu-writing-class-2014 [V]. Olson's ABT: review of "Houston, We Have a Narrative", https://ian.umces.edu/blog/randy-olsons-new-book-houston-we-have-a-narrative [V], plus University of Chicago Press blog https://pressblog.uchicago.edu/2015/11/18/from-aristotle-to-south-park-an-online-seminar-with-randy-olson.html [V] (states Olson adapted ABT from the South Park "Rule of Replacing", replacing "and" with "but" or "therefore").

Parker (quote): take the beats of your outline "and if the words 'and then' belong between those beats, you're [in trouble]... What should happen between every beat that you've written down, is either the word 'therefore' or 'but'." Stone: the causation between each beat "that's a story."

Olson: ABT = And (setup/momentum), But (conflict), Therefore (resolution). Bad forms: AAA (and, and, and = endless data, no tension) and DHY (despite, however, yet = random walk of distracting detail). Process: write an informational ABT (too much), a conversational ABT (too little), then the "keeper" ABT (just right).

Rules (automated):
1. Write the beat list. Between every pair of consecutive beats write the connector. Allowed: BUT, THEREFORE, SO, BECAUSE OF THAT. Forbidden: AND THEN, ALSO, MEANWHILE (unless it creates a BUT). Any forbidden link = rewrite the beat so it is caused by or opposed to the previous one.
2. Whole-video ABT sentence (the logline), required for every video: "[Subject] wanted X AND [ordinary context], BUT [obstacle], THEREFORE [action that defines the arc]." 15-25 words. This is also the 15 s Reel script.
3. Distribution in 60 s: AND section at most 25% of runtime (15 s). First BUT by 25-30% (15-18 s). Remaining time alternates THEREFORE and BUT at roughly 8-12 s intervals [my numbers, U].
4. List-shaped content ("born, studied, married, discovered, died") = AAA. Fail it.

60 s example: "Mary Anning grew up poor on the Dorset cliffs AND became the best fossil finder alive, BUT men with money took the credit, THEREFORE she kept digging until the fossils themselves proved the case." 

---

## 7. Kurt Vonnegut's story shapes (and Reagan et al. data)

Sources: Vonnegut's lecture text via https://themarginalian.org/2012/11/26/kurt-vonnegut-on-the-shapes-of-stories [V]; computational study "The emotional arcs of stories are dominated by six basic shapes", Reagan, Mitchell, Kiley, Danforth, Dodds, EPJ Data Science 5:31 (2016), https://epjdatascience.springeropen.com/articles/10.1140/epjds/s13688-016-0093-1 [V for the six arcs and download findings].

Vonnegut: axes are Good/Ill Fortune (G-I) and Beginning/Entropy (B-E). "Man in Hole": somebody gets into trouble, gets out; "It is not accidental that the line ends up higher than where it began." "Boy meets girl" (up, down, up), "Cinderella" (low start, rise, setback at midnight, rise higher) and Kafka (down, never recovers). Plus a marketing tip: start the story higher on G-I because audiences prefer not to hear about people who are poor or sick.

Reagan et al. (1,327 Project Gutenberg books): six arcs: Rags to riches (rise), Tragedy (fall), Man in a hole (fall-rise), Icarus (rise-fall), Cinderella (rise-fall-rise), Oedipus (fall-rise-fall). By downloads, "Icarus", "Oedipus" and two sequential "Man in a hole" arcs were the most successful (the authors note downloads are "only a rough proxy" and this is old fiction, so do not over-read it for short video) [V].

Rules:
1. Choose the arc shape before writing. For a biography, map the life onto ONE of the six, then cut anything off that line. Man in a hole = recovery stories; Icarus = fame-and-fall; Cinderella = recognition after being dismissed; Oedipus = hubris-fall-partial-redemption-fall.
2. Write the emotional value (-5 to +5) for each beat; plot the line; it must match the chosen shape. A flat line = fail (same test as McKee's value shift).
3. For a 60 s video make the lowest point at 55-70% (see Save the Cat) and end higher than the start for Man in a hole / Cinderella (Vonnegut: ending higher "is encouraging").
4. Vonnegut's Hamlet point: ambiguity ("we don't know what the good news is") is allowed but is a deliberate choice; use it only when the real record is truly ambiguous (e.g. disputed historical outcome).

60 s example (Anning): Cinderella shape: low (poverty), up (finds the skeleton), down (men take credit, excluded from the society), higher (her expertise is cited in the end and posthumously).

---

## 8. Character: want vs need, stakes, obstacle, transformation

Sources: McKee notes (https://sive.rs/book/Story) [V]; Andrew Stanton, "The clues to a great story" via NPR transcript https://npr.org/transcripts/186301708 [V]; BBC Writers / The Script Factory, "Short Film: Creating the Dramatic Concept" https://bbc.co.uk/writers/blog/short-film-dramatic-concept [V]; Pixar rules (section 4).

Key statements:
- McKee: "The protagonist has a conscious desire. The protagonist may also have a self-contradictory unconscious desire." The truly passive protagonist is a "common mistake". The measure of a desire's value "is in direct proportion to the risk involved in its pursuit."
- Stanton: "make me care" is the greatest story commandment. Drama is "anticipation mingled with uncertainty" (quoting William Archer). Give the audience "well-organized absence of information" and let them "work for their meal" without noticing. Stanton on Woody: make a likeable person and then put them "in that one scenario that shows their flaw."
- BBC/Script Factory: for short films, one main character, one clear conflict, but the conflict needs two layers: give the character TWO wants that become incompatible. "A turning point is only reached when a character hits a point of failure." Also: "A 'situation' details a character's conflict and what they feel about it. Whereas a story follows what they actively DO to solve that conflict." They also say strong shorts capture "a crunch point in a character's life."

Rules (a 4-line character card required before scripting):
1. WANT (external, visible, one sentence), NEED (internal, what they must accept or learn), STAKES (what they lose if they fail, in concrete terms, not "everything"), OBSTACLE (a person, institution, or condition that can be filmed), TRANSFORMATION (before state to after state, one word each).
2. The want must be filmable in the first 10 s as an action or object. The need is revealed by the climax choice, not narrated.
3. Two-want test for 60 s: list a second want that conflicts (e.g. "recognition" vs "keeping the family fed"). The midpoint is where the two collide.
4. Active-verbs test: every beat has the subject doing something (digs, writes, refuses, sells). Beats where things merely "happen to" the subject fail Pixar #13 / McKee passive-protagonist rule.
5. Stakes test (McKee): "If they fail, does life go back to normal?" If yes, rewrite the stakes.

60 s example: WANT = a living from the cliff; NEED = to be believed as a scientist, not a seller; STAKES = the family's food and her name; OBSTACLE = class and sex barring her from the Geological Society; TRANSFORMATION = "dismissed" to "cited".

---

## 9. Making a historical figure relatable in seconds

Sources: Stanton (above) [V]; Save the Cat "save the cat" moment (filmdaft) [V]; McKee (character is choice under pressure) [V]; Sorkin on biopics, https://wired.com/2015/10/aaron-sorkin-turning-steve-jobs-film-icon and https://businessinsider.com/aaron-sorkin-steve-jobs-isnt-a-biopic-2015-10 [S: I only saw search snippets of both]; BBC short-film advice on "a crunch point" [V].

Sorkin (snippets): "When you're doing a biopic, it's very hard to shake the cradle-to-grave structure that audiences are so familiar with" and he did not want "the cradle to grave story where we land on the greatest hits along the way." He built Steve Jobs around three product launches [S, per thepitchmaster.com summary].

Rules (my synthesis, grounded in the quotes above):
1. Open on a person at an age and moment where they are ordinary and wanting something, not on the date of birth or the legacy. Birth and death dates go in captions, not the story.
2. Give them one human detail within the first 8 s: a want that anyone shares (to be believed, to feed a family, to win a bet, to be left alone) plus one specific object or habit (the hammer, the shoes with holes, the tide chart).
3. Include a "save the cat" micro-beat in the first 10% (a kindness, a joke, a risk taken for someone else) for any figure who is morally ambiguous or remote.
4. Show a flaw under pressure at least once (Stanton's Woody lesson) so the audience trusts them (e.g. stubbornness that costs her).
5. Replace the era with a single concrete stake: not "the Industrial Revolution" but "if the fossil is a fake, no one will ever hire her again."
6. Use "you" or second-person bridge once ("you would have done the same") only if the character's choice is relatable; otherwise skip (heuristic, [U]).
7. Pick ONE crunch point (BBC) as the video's spine. Everything before is setup, everything after is consequence compressed to one line.

60 s example opening (0-8 s): "She was twelve, her father had just died owing money, and the only thing she owned was a hammer." (illustrative)

---

## 10. Biography and documentary storytelling: one throughline, show the turning point

Sources and confidence:
- Ken Burns, "emotional archaeology": https://documentary.org/feature/accidental-historian-ken-burns-mines-americas-past [S: snippet], https://npr.org/transcripts/759839035 [S: snippet]. Quote: not "excavating the dry dates and facts" but an "emotional archaeology"; sentimentality and nostalgia are "the enemies of good anything." Burns also says (LA Times snippet, https://latimes.com/archives/la-xpm-2009-sep-26-oe-morrison-burns-26-story.html [S]) "we negotiate that complication by superimposing structure, story, metaphor."
- Kurzgesagt process: Medium by Lizzy Steib https://medium.com/@Kurzgesagt/how-research-and-factchecking-work-at-kurzgesagt-f5b239188255 [V partial: confirms a writer "shapes the story and angle of the video" after research]; their video "Can You Trust Kurzgesagt Videos?" transcript (YouTube https://youtube.com/watch?v=JtUAAXe_0VI, [S: snippet]): "The plan is to find a story worth telling. Is there something surprising to learn? Is there a larger context or a new perspective, or will it be an overview or introduction?" Also "about a dozen drafts" [S: vendor blog viducer.ai].
- Johnny Harris (ex-Vox): https://tryathens.com/blog/johnny-harris-writing-advice [V that the page says this; [S] as a representation of Harris because the page is a third-party blog summarising a podcast]: visual anchors first; promise about what the video covers in the first 30-60 s (long-form); three-act (hook with question or mystery, development with evidence, resolution/takeaway); alternate visual anchors and information.
- Oversimplified: I could not find a verifiable primary source on structure [U]; do not attribute rules to it.
- Pixar shorts: only evidence read is Stanton's account of WALL-E: dialogue-free storytelling relying on music, lighting, and "well-organized absence of information" [V]. Other claims about Pixar shorts are [U].
- McKee for documentary use: "Select only a few moments but give us a lifetime." [V]

Rules:
1. THROUGHLINE: write one sentence "This is the story of how [subject] [verb] despite [obstacle], and what it cost." Every fact must serve that sentence or be cut. Target facts used in a 60 s video: 4-6 facts total [my heuristic, U]. Kurzgesagt-style test: is there something surprising, a larger context, or a new perspective? If none, change the angle.
2. SHOW THE TURNING POINT: choose the single moment where the subject's course changed (a choice, a failure, a discovery) and give it the most screen time (about 10-15 s of a 60 s video). Put it at the midpoint or crisis, not buried.
3. Every statistic and date must pass the McKee value test: does it change what the audience feels about the subject's situation? If not, move to a caption or cut.
4. VISUAL ANCHORS (Harris): for each beat, name the image or document that proves it before writing the line. Script follows picture.
5. Emotional archaeology (Burns): choose the one human feeling per beat (fear, shame, pride, relief) and let archival visuals carry it; avoid nostalgia and sentimentality (do not use swelling-music cliches to tell the viewer what to feel).
6. Do NOT structure by chronology unless chronology is the cause chain. Sorkin's warning against cradle-to-grave applies.
7. Final line returns to the promise of the opening (Harris: promise, then payoff; Stanton: ending determines everything).

60 s example throughline: "This is how a poor girl with a hammer out-found the men with titles, and what it cost her."

---

## 11. Short-form specifics: hook, open loops, payoff, loops, retention

### 11a. Hook windows (platform sources)

- Meta (Facebook video ads, tips page): "65% of people who watch the first three seconds of a video will watch for at least ten seconds and 45% continue watching for thirty seconds." Also: "up to 47% of the value in a video campaign was delivered in the first three seconds, while up to 74% of the value was delivered in the first ten" (Nielsen). Also: captioned ads raised view time by an average of 12%; "41% of videos were basically meaningless without sound"; people recall mobile News Feed content after seeing it for only a quarter of a second (Fors-Marsh). Source: https://www.facebook.com/business/news/updated-features-for-video-ads [V]. Caveat: Facebook feed ads from about 2016, not Reels; "3 seconds" is a Meta unit of measurement (a 3 s view) and is not a law of nature.
- Meta, "The Science of the Hook" (Dec 15, 2025): hook = "text, visual, and audio components that grab and hold attention in the first few seconds"; three text-hook types: value promise, statement of intent ("Watch me style my living room with only three items"), question/invitation. Advice: A/B test hooks and watch retention. https://business.facebook.com/business/news/the-science-of-the-hook-how-to-supercharge-your-reels-performance [V].
- Instagram creators blog: "The first three seconds are critical!" https://creators.instagram.com/blog/instagram-reels-creators-simplify-video [S: snippet].
- TikTok for Business "Creative Codes": recommended three-part structure Hook / Body / Close; "90% of ad recall impact is captured within the first six seconds" (TikTok Value of View analysis, 2020); hook with "suspense, surprise, and emotion"; "faster scene changes typically draw viewers in early"; text overlays "increase view time". https://ads.tiktok.com/business/en/blog/creative-best-practices-top-performing-ads [V]. TikTok Creative Center says the first 2 s are most valuable for ad recall ("50% of total impact") https://ads.tiktok.com/business/creativecenter/quicktok/online/5_creative_tips/pc/en [S: page returned HTTP 500 for me; only a snippet]. Both are TikTok ad research, not organic.
- YouTube Shorts: analytics report "Viewed vs swiped away" ("the percentage of times that viewers viewed your Shorts versus swiped away") https://support.google.com/youtube/answer/12942217?co=YOUTUBE._YTVideoType%3Dshorts&hl=en-GB [V]. As of 24 Aug 2026 a "view" counts from the first frame and the old definition is renamed an "engaged view" (watching "past the initial seconds"); analytics like retention remain anchored on engaged views. https://blog.youtube/inside-youtube/engaged-views-youtube-explained [V]. A separate YouTube blog snippet says an engaged view "does not include any loops" [S]. YouTube does not publish the exact second threshold [U].

Hook rules for the agent:
1. Hook is visual + text + audio at once; by 1.0 s there must be a visible change or movement, by 3.0 s the viewer must know what the video is about or what question it raises. (Windows from Meta/TikTok data above; the 1.0 s figure is my tightening of TikTok's 2 s window, [U].)
2. Use one of: (a) value promise ("How one girl rewrote science with a hammer"), (b) statement of intent ("In 60 seconds: the fossil hunter history erased"), (c) question/invitation, (d) in-medias-res image of the climax or turning point with a spoken line ("She was twelve, and she'd just found something that shouldn't exist"). (a)-(c) are Meta's categories, (d) is mine.
3. Design for sound-off: burned-in captions on every spoken line (Meta: captions raised view time 12% on average; TikTok: text overlays raise view time).
4. Do not open with a logo, a title card, a date, "Hi guys," "Today we will talk about..." or a greeting. (Heuristic derived from the first-3-second data; [U] as a ban list.)
5. Do not answer the hook question before the final 20% of runtime.

### 11b. Curiosity gaps and open loops

- Loewenstein (1994), "The psychology of curiosity: A review and reinterpretation", Psychological Bulletin 116(1), 75-98. The information-gap theory views curiosity as arising when attention focuses on a gap in one's knowledge. Abstract read at https://psycnet.apa.org/record/1994-41058-001 [V partial: the abstract was cut off, the "gap" claim comes from a CMU PDF snippet [S]]. Application to video is my extension, [U].
- Stanton: "well-organized absence of information that draws us in" (NPR transcript) [V]. McKee: "To set up means to layer in knowledge. To pay off means to close the gap by delivering that knowledge." [V].
- Zeigarnik effect: popular blogs cite it for cliffhangers, but I could not find a reliable replication-grade source; do not rely on it [U].

Rules:
1. Open exactly one MAJOR loop in the first 3 s (the hook question) and close it in the last 8-12 s (payoff). Never close it early.
2. Open 1-2 MINOR loops in the middle ("but the part nobody mentions came next") and close each within 6-10 s [my numbers, U].
3. A loop must be a specific, answerable question, not vague intrigue ("you won't believe..."). Test: can you write the answer in one sentence? If not, the loop is fake.
4. Every loop opened needs a payoff line tagged in the script. Unclosed loops = fail (also Chekhov-style setup and payoff in McKee).
5. Never promise something the video does not deliver (my rule; a vidpros.com summary of MrBeast-team advice says "don't overpromise" [S]).

### 11c. Retention and pacing

- MrBeast production document (leaked, 2024): the creator guide stresses the first minute/30 s, "no dull moments," and a strong ending. https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production [S], https://herpaperroute.com/leaked-mrbeast-document [S]. I did not read the original PDF. The doc is about long-form YouTube, so only the principle (front-load, no dead beats, strong payoff) carries over.
- TikTok: faster scene changes draw viewers in early (Neuro-Insight analysis in the TikTok Creative Codes page) [V].
- Johnny Harris: alternate visual anchors with information to reset attention [S].

Rules:
1. Visual change (cut, camera move, new graphic or text) at least every 3 s on average in a 60 s video; no static frame longer than 4 s except the single deliberate "stillness before climax" beat [my numbers, U].
2. Each 6-8 s block must contain a new piece of information or a new emotional value, not a restatement (this matches the Save the Cat escalation test).
3. Cut every sentence that begins with throat-clearing ("So,", "Now,", "It is worth noting that").
4. The last beat gets a visible change of pace (slower, quieter) so the payoff reads as an ending, not a trailing-off.

### 11d. Loopable endings

- Creator and tool blogs claim seamless loops raise average view duration and replays; the best figure I found was a vendor's own sample (shortlens.app: Shorts at 100-150% retention reached 1,000 views 54.3% of the time vs 25.5% for 70-90%, n=325 Shorts under 20 s) https://shortlens.app/research/over-100-percent-retention [S, vendor data, small sample, not a platform statement]. Treat as directional only.
- Platform change: YouTube now counts a view from the first frame and treats retention on engaged views, so the old "loop to inflate views" logic may behave differently [V: blog.youtube Aug 2026; effect on loops [U]].

Rules (all [U] as growth advice, but sound as craft):
1. For Shorts/Reels/TikTok under 30 s, end on a line or image that can lead straight back into the first frame (last word completes the first sentence, or last frame matches the opening frame).
2. Never end with "thanks for watching / subscribe / follow" (a creator video says the viewer "hears the outro and is going to swipe away", YouTube https://youtube.com/watch?v=8z4QODTkaHc [S: snippet]). Put the CTA in the caption or end on a payoff that needs no CTA.
3. For biography, a loop line is the mirror image: open with the plaque, end with the child at the cliff, or open "She was twelve" and end "...and that is why she stopped being twelve."

---

## 12. Short-film notes (not Reels): one idea, crunch point, two layers

Sources: BBC Writers/Script Factory https://bbc.co.uk/writers/blog/short-film-dramatic-concept [V]; HSM University summary "one character, one situation and one turn or revelation, starting late and ending early" https://hsmuniversity.org/us/course/film-210-screenwriting-and-visual-storytelling/lesson-5-structure-ii-short-films-and-series [S: snippet].

Rules (for 1-10 min films):
1. One protagonist, one clear conflict with two layers (two incompatible wants).
2. Start late, end early: begin on the crunch point day, not the backstory.
3. A turning point requires failure of the character's first plan; then the character picks a new, costly direction.
4. Short films have the same 5-part design (McKee) but the Save the Cat percentages still hold as proportions.

---

## 13. Final checklist: 24 testable rules for any script

Run these in order. A script passes only if every item is YES. Where a number is given, it is either sourced above or marked as my heuristic.

Structure and causality
1. Logline test: the script has a single ABT sentence (And ... BUT ... THEREFORE ...), 15-25 words. (s6)
2. Connector test: between every pair of consecutive beats, the link is BUT or THEREFORE/SO/BECAUSE OF THAT. Zero "and then." (s6, Parker/Stone)
3. Story Spine test: all 8 spine sentences exist and are filled with specific content. (s4)
4. Shape test: the emotional arc maps onto one named shape (Man in a hole, Cinderella, Icarus, Oedipus, Rags to riches, Tragedy), with an emotional score from -5 to +5 for each beat. (s7)
5. Value-shift test: every beat changes the character's situation (start value is not equal to end value). Any beat with no shift is cut or merged. (s1)
6. Gap test: each complication states "expected X, got Y." (s1)
7. Ending-first test: the final image/line was written before the middle, and it mirrors the opening image or answers the hook. (s4 rule 7, s2)

Timing (for a 60 s runtime, scale linearly for other lengths)
8. Inciting incident occurs by 6.6 s (11%) plus or minus 3 s. (s2)
9. First BUT occurs by 15-18 s (25-30%). (s6, my number)
10. Midpoint reversal at 30 s plus or minus 4 s. (s2)
11. Lowest point (All Is Lost/crisis) at 41 s plus or minus 5 s (68%). (s2)
12. Climax action is complete by about 52 s (87%) and the last 8 s are only resolution plus payoff plus loop line. (s2, s11)

Character
13. Character card complete: WANT, NEED, STAKES, OBSTACLE, TRANSFORMATION, each one sentence. (s8)
14. The want is visible as an action or object within 10 s. (s8)
15. Stakes pass McKee's test: failure means life does NOT go back to normal; stakes are concrete (a thing the viewer can picture losing). (s8)
16. The subject performs at least one choice under pressure that reveals the need, and at least one flaw or failed attempt is shown. (s1, s8, Pixar #1 and Stanton)
17. A "save the cat" or human-detail beat appears in the first 10 s for any historical figure. (s2, s9)

Documentary and biography
18. One-sentence throughline written; every fact serves it. Facts that fail the value test (s1) are in captions or deleted. (s10)
19. Not cradle-to-grave: the script does not begin with birth and does not list life events in date order unless each step causes the next. (s9, Sorkin)
20. One turning-point moment gets the most time (10-15 s of 60 s) and a named visual anchor (image/document/object). (s10)

Short-form hook, loops, retention
21. Hook: 3-second hook check: by 1 s something visually changes; by 3 s the viewer knows the topic or question; hook is a value promise, statement of intent, question, or in-medias-res image. No logo/greeting/date opener. (s11a)
22. Loop accounting: every question opened has a tagged payoff line; the main hook question is answered only after 80% of runtime. (s11b)
23. Sound-off pass: every spoken line has on-screen captions and the story is understandable muted. (s11a)
24. Ending is loopable or ends on the payoff line; there is no "thanks for watching / subscribe" outro. (s11d)

---

## What I could not verify

- pixar.com/blog/22-rules-of-storytelling returned 404; the 22 rules text is from a repost, wording is the widely circulated tweet text.
- Snyder's original page numbers: I used FilmDaft's summary, not the book.
- McKee: quotes via Derek Sivers' reading notes, not the book.
- Harmon's own original 8-step write-up not fetched; StudioBinder and Book Designer summaries used.
- Johnny Harris, Ken Burns, Sorkin, Kurzgesagt quotes: several are search snippets or third-party summaries; open the source URLs before quoting them in public.
- Oversimplified, Vox beyond Harris, Pixar shorts structure: no reliable primary found; no rules attributed.
- Zeigarnik effect for cliffhangers: no reliable support found; not used as a basis for any rule.
- Exact seconds YouTube treats as "stayed to watch": not published in what I read.
- Loop and over-100%-retention claims: vendor data only.
- All second-by-second timings other than the Save the Cat percentages and the cited platform windows are my own allocations, marked [U] where used.
- Mary Anning facts in the examples: from general knowledge, unchecked.

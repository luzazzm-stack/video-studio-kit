# Lessons from a real ad project. Read these before starting.

| Mistake | What happened | Do this instead |
|---|---|---|
| Paraphrased handoff | A new session made 8 videos from my summary, and all were rejected | Quote the user's rules verbatim; point at the files |
| Describing refs in text | "Airbnb-style" summaries produced generic motion | Watch the refs (frame sheets plus a Gemini JSON) and compare stills side by side |
| Rigid scene specs | The output looked templated | Use the refs as the craft bar and the brand rules as guardrails, and design freely |
| Old overlays reused | The user asked for NEW motion graphics; I sent old pack overlays | Never add asset suggestions that contradict the request |
| "Mute original audio" | Threw away the whole SFX design | Re-time the existing SFX through the edit map |
| Chopped reference audio as SFX | It sounded like distorted clicks | Use real SFX files and clean mixing; check for 0 clipped samples |
| SFX too quiet | The reviewer, and the user, heard "no sound effects" | Measure them; SFX within about 3–6 dB of the music at hits |
| 4-sample motion blur | Visible ghost copies | Adaptive blur: 16 sub-frames only on fast moves |
| Blank frames at transitions | White or teal empty frames | Overlap the next element before the cover ends; run `qa.py` |
| Hard cut to the end card | The shrink animation was hidden under a layer | Check the z-order of transition layers |
| Stock footage | The user rejected it | Own footage with people; ask the user which folders |
| Chasing an AI score | Gemini plateaued at 5/10 and rates refs 6/10 | Use the reviewer to find bugs; the user is the judge |
| Long full renders without a check | Wasted hours | Stills and a 6 s test, then approval, then the full render |
| Disliked music | "Rise to the Rooftop" rejected; the music box was called "sleepy" | The user picks the track |
| Unverified claims | "1,000+ happy customers" | Only facts the user has confirmed |
| 720p, grainy, over-saturated or high-contrast clips used | The user rejected the footage | Filter footage first: short side ≥1080, sharp, clean, natural grade. Inventory assets BEFORE forming the idea |
| Full video rendered unasked | Wasted tokens; the user hadn't supplied the footage yet | Render only on the user's explicit "go" |
| Console windows on a shared render machine | The user was using it; job windows got Ctrl+C-closed twice | start jobs there hidden, never in a visible window |

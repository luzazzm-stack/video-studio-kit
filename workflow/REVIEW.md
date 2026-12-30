# Review: somebody who can say no

The maker does not judge the own work. `scripts/qa.py` finds broken things; it cannot see that a film is boring, generic or unclear. This page does. Do it on the script, on the storyboard and on the finished film.

## 1. Before anything is built: the script
Write the answers into `PLAN.md` under "Script check". One NO = rewrite, not build.
1. **Swap test:** put another subject into the first line and the title ("bed mites" → "coffee"). Does it still work? Then it is too generic: NO.
2. **First line:** does it say something that only this film can say, with a picture that shows it at once? A question everybody has heard, "Did you know", or a mood picture: NO.
3. **One sentence:** why would a stranger send this to one certain person? No answer: NO.
4. **Read it aloud.** Every sentence is one the viewer would miss if it were gone.
5. Every fact has a source.

## 2. The fresh reviewer
A **new helper agent** (Claude Code: Agent tool; opencode: a new sub-agent; none there: a new chat) for every round. It gets the files and the questions below and **nothing else**: not the story, not what was fixed, not what you hope. A reviewer that already saw an earlier round is not fresh. Files get neutral names (`1.jpg`, `2.jpg`), because a file name tells the story too.

**A. Hide the words** (storyboard and film): give the pictures without titles, captions and shot names.
> For each picture, write: who or what is it, what is happening, what else could it be, and what is unclear. Then write the story in two sentences. Do not guess kindly. If you do not know, write "I don't know".

Compare it with the plan. A picture read wrongly fails, however pretty it is.

**B. The finished film:** give the frame sheets (`scripts/sheet.py video film.mp4 s.jpg --fps 2`), close pictures of the 5 most important moments, 5 frames before and after every join, and the transcript.
> You are a viewer who owes nobody anything. 1) At which second would you scroll away, and why? 2) What is this film about, in one sentence? 3) The three things that look cheapest or most wrong, with the second. 4) Where do two neighbouring pictures show the same thing? 5) Which shot does not belong to the same film? 6) Hands, eyes, faces, text: anything a person would laugh at? 7) Would you send it to somebody? To whom? Answer with YES (show it) or NO (fix first), and the one most important fix.

## 3. The rule
- **NO, or a FAIL in `qa.py`, or a point NOT MEASURED that matters for this film: it is not finished** and is not shown as finished.
- Fix the most important thing first, then a **new** fresh reviewer. After 3 rounds stop and show the user where you are and what still fails.
- Tell the user the result as it is: what the reviewer said against it, what you fixed, what you left and why. No score, no "it looks great".
- What the user says always counts more than the reviewer. A complaint: `ROUTER.md`, section 6.

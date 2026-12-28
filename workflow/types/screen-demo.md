# Screen demo, tutorial, how-to

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
Someone must learn or believe something by watching a screen: a feature, an app tour, a bug, a course lesson. For a promo that sells the product use `workflow/types/ui-promo.md`.

## Intake (ask, short)
- The one thing the viewer can do afterwards. Who are they: new or experienced?
- Is there a recording? If not: a public page can be captured (`node scripts/site_shots.js`, `npx hyperframes capture <url>`); a private app is recorded by the user.
- Voice: user's own, a saved voice, or captions only. Length, aspect, language.
- **Private things on the screen** (names, mail, keys, customers)? They are covered before anything else.

## Recording rules (send these to the user)
Test account, clean desktop, notifications off, browser zoom 125-150 %, record at 1440p or more, move the mouse slowly, wait one second before and after each click.

## Structure
| Part | What |
|---|---|
| 0-3 s | the finished result, not a title |
| steps | one step = one sentence = one visible action |
| end | the result again, and the one next step |

## Steps
1. Transcript and scene changes: `scripts/transcribe_local.py`, `crv`. Cut waiting, loading and wrong clicks.
2. **Zoom to the action:** start 0.3-0.5 s before the click, land before it, hold until the result is read, then move on. Between two near places pan, don't zoom out and in.
3. Point with one mark (ring, spotlight, enlarged cursor), one style in the whole film.
4. Real text stays readable on a phone: anything smaller than 24 px at 1080 wide gets a zoom.
5. Cover private parts with a solid box that follows the content. Blur can sometimes be read.
6. Voice leads, clicks are heard softly, music low or none.

## Quality bar
- A new user can repeat it by pausing.
- Never more than about 4 s without a change, never a click the viewer could miss.

## Rejected / never do
- The whole desktop shown small.
- Zooming on every click.
- Real customer data on screen.

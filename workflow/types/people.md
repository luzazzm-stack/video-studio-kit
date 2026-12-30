# People and faces (3D and 2D characters that act)

Paths are relative to `KIT`. Read this before any shot in which somebody looks, feels, reaches or walks. Making the model: `types/3d.md`. Drawn talking characters: `skills/2d-animation`. A generated clip is often the better tool for a person who must act naturally: see `workflow/ROUTER.md`.

Marks: **[ours]** learned from pictures the user rejected. **[read]** a number from other open projects (most from Bloodshot, MIT), **not tested by us**: a starting value, the picture decides. No mark: craft advice.

## Before anything moves
1. **One still picture first.** Face close, in the real light. Show it, wait for the OK. No animation before that. [ours]
2. **Write the acting as a table:** time | what the person notices or wants | what moves first | what stays still. One verb per beat (notices, hides, gives up), not a mood ("sad").
3. **Three outlines** for the shot: the decision, the strongest pose, the result. Filled black they must still be readable.

## The eye [ours]
- The opening is an **almond, not a circle**: the inner corner a little lower, the upper lid covers the top of the iris, the lower lid touches its bottom. A full ring of white around the iris means terror, so use it only then.
- Dark iris with a darker edge, dark pupil, **one** light point, in the same place in both eyes, on the side of the main light.
- The lids have thickness and lie on the ball. The upper lid throws a small shadow on the eye: without it the eye looks glued on.
- The white is never pure white. A tear is thin and wet along the lower lid first, then it runs; it is not a ball.

## The head is one solid piece [ours]
Skull, ears, eyes, teeth and hair move together as one. Only a small band at the neck bends. When the jaw, cheeks or forehead bend with the neck, the face becomes a monkey or a rubber mask. In Blender: weight every head point 100 % to the head bone and blend only over the neck.

## Looking and blinking
- **Eyes first, a short pause, then the head.** The eyes are at the target after 0.2-0.35 s; the head starts 2-6 frames later, turns less far, and stops softly. [read]
- Both eyes aim at **one point in the scene** (a target object), never two separate angles.
- Real eyes jump and rest. They do not glide, except when they follow something that moves.
- **No regular blinking while somebody watches or is afraid.** A clock-like blink looks like a robot. A blink belongs to a change: a new thought, a head turn, relief.
- A blink: closes in about 0.04 s, opens in about 0.08 s, together 0.12-0.17 s; the upper lid does nearly all of it. A calm talking person: about every 3 s, never evenly. [read]
- Waking up is a different movement: slow, not in one go, the two lids not exactly together.

## Feeling, shown by timing
| What | How |
|---|---|
| Fright | first a small pull **the other way** (about 15 % of the move, in the first fifth of the time), then the jump, then **hold**. Eyes widen, breath stops, shoulders go up [read] |
| Held fear | almost nothing moves. Only breath, a small eye jump, a swallow. Stillness is the acting: do not add motion because a check says "nothing moves" |
| Slow, careful hand | starts slow, stops slow, on a slight **curve**, never a straight line. Fingers open before they arrive. It may stop halfway |
| Lifting something heavy | a dip before the lift, the weight arrives in the body after the hand has contact, a small settle at the end |
| Result of an action | the eyes check it; hold about 0.4 s before the next beat [read] |
Two versions feel the same? Change which body part leads, or how long you hold, not the curves.

## Body
- Limits: elbow bends to 148°, knee to 153°, finger links about 85° / 108° / 80°, wrist twist about 70°. An arm raised above 55° lifts the shoulder too. [read]
- **Balance:** straight down from the middle of the body lies between or on the feet, unless the person is falling, walking or leaning on something.
- A foot that stands does not slide. A hand that holds does not slip.
- Never the same on both sides: one arm does the action, the other a little, later. Two people never move in step.
- Breathing about every 1.5 s when excited, slower at rest; 4 mm at rest, up to 17 mm when exhausted. [read]
- Check it: `blender -b file.blend -P KIT/scripts/pose_check.py` lists joints bent too far, sliding feet and lost balance.

**The worst poses, look for them on the sheet:** straight locked knees and elbows · both arms doing the same · hand going through the body or object · chin into the neck · eyes looking past the target · feet pointing where nobody could stand · fingers as a flat fan · floating above the floor.

## The same person young and old
One skeleton and one performance for both; change proportions and timing, not the acting. [read]
- Young: shorter legs and arms, bigger head, quicker starts, overshoots a little.
- Old: one "tired" slider from 0 to 1 that lowers the hips and head, rounds the back, makes every phase 20-40 % longer, the reach shorter and the breath bigger. Bones never change their length during the shot.

## Speaking
Mouth shape comes 0.05 s before the sound. Lips really close on M, B, P; teeth touch the lower lip on F, V. Blink on a closed mouth, not on an open vowel. [read]

## Show in this order
1. Still of the face (OK) → 2. grey test of the movement, 480p, with sound → 3. sheet at 8 pictures a second of every face moment → 4. two final frames → 5. the shot.

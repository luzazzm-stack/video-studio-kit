# Joining shots made with different tools

Paths are relative to `KIT`. Read this when `PLAN.md` has more than one tool, or when two shots do not flow into each other. Working rules, not laws: look at the result.

## 1. Agree before anything is made
Write these five in the "Look" part of `PLAN.md`. Every tool gets the same ones.
| What | Why it gives a mix away |
|---|---|
| **Light:** where it comes from, warm or cool, soft or hard | two suns in one film |
| **Camera:** eye height, wide or long lens, how much it moves | a flat shot next to a deep one |
| **Colour:** 3-5 colours, how dark the darkest and how bright the brightest part is | one shot looks washed out |
| **Texture:** grain or clean, sharp or a little soft | clean 3D next to a grainy clip |
| **Movement:** frame rate, motion blur or none, fast or calm | one part looks like a game |

Same size, same frame rate and the same colour tags (bt709) for every clip. Shots in the wrong rate are converted before the edit, not in it.

## 2. Layers inside one shot
From back to front: background → main object → things in front → light and dust → words. Each layer comes from its best tool.
- Blender: render the object on a see-through background (`film_transparent`, PNG or EXR) with its **shadow as its own layer** (shadow catcher). An object without a shadow floats.
- Generated or painted background: make it first, then copy its light direction, lens height and colours into the 3D scene. A picture can also light the scene as its surroundings.
- Generated clip with something exact on it (a screen, a label, a price): generate it blank, then place the real screen or text on it in code or Blender, following the surface. Fingers and hair that cross it go back on top.
- Edges: check the cut-out on black and on white. A bright or dark line around it means the edge must be pulled in or softened.
- Words, logos, prices and real app screens are always made in code or taken from the real thing, never by an AI model.

## 3. From one shot to the next
For every join write in `PLAN.md` **what is carried over**: the same object in the same place, the same direction and speed, the same shape, the same colour filling the frame, or the same sound. Nothing is carried: it is a hard cut, and it needs a reason (a beat, a joke, a shock).
- The viewer must be able to say how a thing got there. A phone in the hand needs the hand taking it out; a badge that goes away needs to go somewhere.
- Between a generated clip and a 3D or code shot: end the first on a still moment or a full-frame shape, and start the next from that same frame. The last frame of clip A can be the first picture for clip B.
- Hide a change of tool inside fast movement, a colour that fills the frame, or something passing close to the camera.
- Do not show the same event twice in two views, unless the second view adds something new.
- Moves and their names: `skills/cut-the-curve`, `skills/seam-craft`. Editing rules: `workflow/CRAFT.md`.

## 4. One finish over the whole film
Do these once, on the joined film, never per clip: colour finish, a little grain, a light vignette if the look wants it, sharpness. Words and logos stay on top of it, clean. Then one sound mix: the same room sound runs under a join so the ear does not hear the cut.

## 5. Check the joins
1. Every join: the 5 frames before and the 5 after, side by side (`ffmpeg -ss <t-0.17> -i film.mp4 -frames:v 10 -vf "scale=300:-2,tile=5x2" join.png`, for 30 frames a second). Look for jumps in size, brightness, light side and position.
2. One frame of each shot on one sheet: would you say it is one film? The odd one out goes back.
3. Play it once without sound and once without looking.

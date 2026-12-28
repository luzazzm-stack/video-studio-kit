# Map / route animation (3D terrain, route lines, globes)

Paths are relative to `KIT`. Universal pipeline: `workflow/WORKFLOW.md`.

## When to use
A video whose main picture is a place: a route drawing across real terrain, an altitude climb, a globe zooming into a country, pins and distances. Often 5–15 s, used as a segment of a reel or ad (combine with `workflow/types/footage-reel.md` or `workflow/types/ad.md`).

## Intake (ask, short)
- The route or places (start, end, waypoints) and the mode (hike, bike, drive). Real route data only.
- The numbers to show (distance, altitude, days): the user confirms each.
- Look: 3D terrain, clean contour map, dotted globe, or flat map? Day or night, colours, accent colour (the brand's).
- Length, aspect (default 9:16), sound (default SFX only, no music or voice unless asked).
- Labels and language; logo or end card.

## Structure (about 7–12 s, scale)
| s | Beat |
|---|---|
| 0–1.5 | Context: globe or region wide, name of the place |
| 1.5–7 | The route draws start to end across the terrain; camera follows the head of the line; an altitude or distance counter climbs; pins dive in at stops (circle reveals) |
| 7–9 | Arrival: the end pin lands, final number held |
| 9–end | Label or end card, short |

## Data and technique
- Terrain: free elevation tiles (AWS Terrarium DEM, zoom 12–13) read in Three.js; routes from an open routing service (OpenStreetMap-based) or the user's GPX. Satellite imagery has licence limits: avoid it unless the licence is clear; credit "OpenStreetMap contributors" and the tile source where required.
- Fake drone flight over a real place: Google Earth Studio (website, Google login). **Never for an ad, a promo or client work:** Google gives no licence for business use, and its credit line must stay visible. For those, use the terrain tiles above.
- Ready blocks first: `npx hyperframes catalog globe` and `skills/hyperframes-registry/SKILL.md` (map overlays, globes); basemap baking script `skills/hyperframes/scripts/bake-basemap.mjs`; `skills/hyperframes/references/film.md` (a real place or map); Remotion maps `skills/remotion-best-practices/remotion-maps/REFERENCE.md` (for over 60 s).
- Counters in tabular figures; one number at a time (`skills/hyperframes/references/types/data.md`).
- Camera moves follow `skills/motion-doctrine/SKILL.md`; SFX on line start, each pin, the arrival (`skills/sound-effects/SKILL.md`).
- Generated terrain art (for example from `python scripts/nv_image.py`) is allowed only as decoration and must not show wrong geography.

## Map stack (layers that build up or lift apart)
A place cut into flat height slices like a paper model, or a map split into layers (ground, roads, buildings, data) that lift apart and close again.
- **Height slices:** real heights from the free Terrarium tiles (`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, height = R*256 + G + B/256 - 32768), smooth a little, cut into 18-26 levels. In three.js draw each level as a plane that hides every point below its height; a few darker copies just under it give the paper edge. Shade each layer near the next one: without it the stack looks flat.
- **Data layers:** same outline for every layer, 3-6 layers, one label each. Lift them one after another, 0.12 s apart, let each settle.
- Colours climb with the height; one accent only for the route or the pin.
- The height numbers on screen come from the user or a source, not from the tiles: tiles are smoothed and show peaks too low.

## Rendering
- WebGL in a headless browser may run in software and cost seconds per frame. Time 3 frames first, then give an ETA from the measured frame time only; never guess.
- Bake frames to PNG and encode with ffmpeg if live rendering is too slow. Do not use multi-sample motion blur per frame (9–30 s per frame, and it crashed a render).
- Stop on the first failed render: never let a shell script carry on, keep stderr, and check the new file's duration before overwriting a delivered file.
- Use `python scripts/render.py page.html DUR out.mp4` (adaptive motion blur: the page's `window.mbN(t)` says how many sub-frames) or HyperFrames' own render; one render at a time on a weak laptop.

## Quality bar
- The line follows the real route; the numbers match the data; labels are spelled right.
- No flat grey terrain, no z-fighting, no text on the horizon; camera never clips into the terrain.
- Test frames at 3–4 timestamps approved before the full render.

## Rejected / never do
- Inventing route data or altitudes.
- Satellite imagery with unclear licensing.
- Giving ETAs that are guesses (they were wrong repeatedly).
- Overwriting a good delivered file with a crashed render.

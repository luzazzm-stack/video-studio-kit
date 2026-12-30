# Page template (deterministic, frame-by-frame)

The renderer loads the page, waits for `window.ready`, then for every frame calls `await renderFrame(t)` and screenshots it. Rules:
- **Pure function of t.** No `Date.now()`, no CSS transitions or animations, no `requestAnimationFrame` loops. Random values must be seeded.
- **Footage = JPG frame sequences.** Swap an `<img>` src per frame and await `decode()`. Never use `<video>`.
- **Stage size = output size** (1080x1920 for Reels). `render.py` takes the size from the fixed width and height of the body, or `--size 1920x1080`. Keep text out of the top ~180 px and bottom ~260 px (platform UI).
- `window.mbN(t)` returns the number of motion-blur sub-frames: 1 normally, 16 during fast moves (whips, zoom-throughs, big flies).

```html
<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;600;800;900&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/SplitText.min.js"></script>
<style>html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000} #st{position:relative;width:1080px;height:1920px;overflow:hidden}</style>
</head><body><div id="st"><img id="clip" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"><h1 id="title" style="position:absolute;left:80px;right:80px;top:700px;margin:0;color:#fff;font:900 130px/0.9 Geist;letter-spacing:-.05em">Every great trek starts here.</h1></div>
<script>
gsap.registerPlugin(SplitText);
const tl = gsap.timeline({ paused: true });                       // ONE master timeline, never played, only seeked
const split = new SplitText("#title", { type: "words,chars" });
tl.from(split.chars, { yPercent: 120, opacity: 0, filter: "blur(12px)", stagger: 0.025, duration: 0.6, ease: "expo.out" }, 0.2);
// ... more tweens at beat times from beatgrid.json: tl.to(el, {...}, BEAT[13])
const pend = []; function setSrc(el, s) { if (el.getAttribute("src") !== s) { el.setAttribute("src", s); pend.push(el.decode().catch(() => {})); } }
const frame = (name, dt, n) => `f/${name}/${String(Math.min(n, Math.max(1, Math.floor(dt * 30) + 1))).padStart(4, "0")}.jpg`;
function render(t) {
  tl.seek(t, false);                                              // GSAP state for time t (false = don't fire callbacks)
  setSrc(document.getElementById("clip"), frame("hero", t, 90));  // footage frame for time t
}
window.renderFrame = async t => { pend.length = 0; render(t); await Promise.all(pend); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); };
window.mbN = t => (t > 3.8 && t < 4.4) ? 16 : 1;
window.ready = Promise.all([document.fonts.ready, ...[...document.images].map(i => i.complete ? 1 : new Promise(r => i.onload = i.onerror = r))]);
</script></body></html>
```

Craft checklist (from an approved ad and its references):
- **One continuous chain:** every scene morphs into the next (a button grows into footage, a card photo expands to full screen, footage shrinks into a card, then the logo). No hard cuts to empty colour.
- **Easing:** expo-out `cubic-bezier(.16,1,.3,1)` for entrances; springs with about 8% overshoot for pops; never linear.
- **Type:** huge, tight tracking (−0.05em), an accent colour on the key word, word-by-word blur-in or masked slide-up.
- **Depth and material:** dark glass panels (blur, 1 px light border, soft wide shadow), a slow aurora/blob background, film grain, a vignette.
- **Signature moves:** typed prompt → tap → burst into footage on the drop; a 3D-tilted card fan; a flying tile wall; a phone mockup; a logo over a blurred wall.
- **Secondary motion** on every hold (drift, float, parallax), so graphics are not still for more than about 0.5 s. (A held face may be: `types/people.md`.)

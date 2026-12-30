# AI video: installed models, hosted models, websites

One script drives every model that has a connection: `scripts/gen_video.py`. Always say which way you'd use, why, and the cost, then get a yes for anything paid.

**Start here:** `python scripts/gen_video.py --ways` shows what works on this computer now. A different order in `~/.video-studio-kit/PERSONAL.md` wins. Without one:
1. An installed model, if ComfyUI answers and the graphics chip is strong enough (free, private).
2. A hosted model the user has a key for (paid, price shown first).
3. Free daily credits on a website, in the user's own browser.

## 1. Installed on this computer (ComfyUI)
- `gen_video.py out.mp4 "prompt" --via comfy [--model ltxv-098-2b-distilled] [--image first.jpg] [--seconds 4] [--aspect 9:16] [--size 768x448]`
- Models with ready workflows: `--models --via comfy` (Wan 2.2, LTX, HunyuanVideo 1.5, MiniMax H3; from the open Framely catalog). Which files, how big, where to put them: `--files --model ID`. Tell the user the size before downloading.
- **Any other model the user already runs in ComfyUI:** in ComfyUI use "Export (API)", put `{{PROMPT}}`, `{{WIDTH}}`, `{{HEIGHT}}`, `{{FRAMES}}`, `{{FPS}}`, `{{SEED}}`, `{{IMAGE}}`, `{{OUT_PREFIX}}` where those values are, then `--workflow file.json`. So a new model never needs new code.
- No ComfyUI yet: Windows with an NVIDIA, AMD or Intel card: the Framely app sets everything up (github.com/luzazzm-stack/framely). Else: github.com/Comfy-Org/ComfyUI, start with `python main.py --listen 127.0.0.1 --port 8188`. Another address: `--comfy URL`.
- Each model has its own licence; the script prints it. Some limit business use or countries: tell the user.

## 2. Hosted, by API (paid)
- **OpenRouter: one key, about 35 models** (Veo, Seedance, Wan, Hailuo, Runway, Grok, FLUX Video and more): `--models` lists them with the price of one clip, sizes, sound, and first/last picture.
  `gen_video.py out.mp4 "prompt" --via openrouter --model google/veo-3.1-lite --seconds 4 [--image first.jpg --last last.jpg]`
- **Gemini key:** `--via gemini` (Gemini Omni Flash, 3-15 s, first and last picture up to 10 s, always with sound; it likes to cut, so write "one continuous shot, no scene cuts" into the prompt). Veo is no longer there: use OpenRouter or fal for it. **fal key:** `--via fal --model fal-ai/...` (also Kling); the script reads the model's own option names, extra fields with `--input '{...}'`.
- Without `--pay-ok <dollars>` the script only shows the price and stops. Add it after the user's yes. Models that charge by tokens show no price: look it up on the model's page first, tell the user, and only then add `--price-unknown-ok` too.
- An option the model cannot do stops the script **before** paying. Internet dropped or window closed after the start: `gen_video.py out.mp4 --resume` fetches the clip that is already paid. Never start it a second time.
- Not tested with real money after the rewrite of 30 Dec 2026 (tested against a copy of the three services): make the first clip a cheap one.
- Test ONE shot and show it before a batch.
- Prompts: camera move, lens, light, motion; one action per clip; 4-8 s.

## 3. Websites with free credits (user logged in, you drive the browser)
Use when the free daily credits on these sites beat paying:
- **Kling AI:** klingai.com, daily free credits, strong motion
- **Google Gemini app / Google Flow:** Veo inside the consumer app, limited free uses
- **Hailuo (MiniMax):** hailuoai.video, free credits
- **Others:** Pika, Luma Dream Machine, Vidu, Higgsfield. Check the current free tier, because it changes often.

How:
1. Ask the user first: "I'd like to use your browser to generate shots on Kling's free tier. OK?"
2. Ask them to open the site and log in themselves. Never handle their passwords.
3. Control the browser with the tool this computer has (Claude in Chrome, or a browser the user opened for you). Use the profile the user names.
4. Type the prompt, upload the start frame if needed, generate, wait, and download into the project folder. Respect each site's terms and daily limits. Don't create accounts or bypass limits.

### Google Flow for pictures (tested 28 Dec 2026, worked very well)
- flow.google.com → Create image → set Aspect ratio 9:16 → write the scene → start. One test gave 2 pictures in under a minute.
- Then use the chat box in the project: one message can ask for up to 8 pictures (tested), one prompt each. Say "do not make any video", because video costs credits.
- Same hero in every scene: make one lead picture per style, then name it as the reference for the next scenes ("same hero design, materials and art direction").
- It tends to keep the same camera view as the reference. Ask for each new angle in its own message.
- The picture address ending in `=s0` gives 756x1344. That is fine for choosing a style, but too small for a final 1080 video.
- Same day: the Gemini API key had no credit (402), NVIDIA FLUX.2 klein blocked harmless prompts, and Pollinations was free but weak, small and watermarked.

## Direct the shot first (28 Dec 2026, from two saved tutorials; not yet tested by us)
AI video looks random because nobody directed it. So:
1. **Grey blockout:** build the scene in Blender from simple grey shapes (place, people as blocks, the object). Animate the camera and the positions. Render a short grey clip.
2. **Send the grey clip as camera and motion reference** to a model that accepts a reference video (Seedance 2.5 in both tutorials), plus pictures of the character and place.
3. **The prompt only says style, light and materials**, and: "keep the exact camera move".
- Special action without 3D: make the START and the END picture (same character), give both to the model, describe the movement between them.
- Same person in every shot: one approved picture is the reference for all others.
- A motion you like: let `crv` watch it, write the prompt from what you see (first frame, move, speed, end), then make your own first frame.
- Prompt for pictures with fixed fields every time: subject, shot, composition, colour, style, depth. Make many, choose few.
- Paid or credits: say the cost and get a yes first.

## 4. Stills that move cheaply
- Generated stills (Gemini / NVIDIA FLUX) with code-driven parallax: cut-out layers, slow push, light sweep. Often enough, and free.

## Editable handoff: FilmCraft (open-source Premiere clone; optional, only if installed)
- `filmcraft-cli.exe` drives it headless: `--save-as p.fcproj run cmds.jsonl` (one {"id","params"} per line), `--project p --save import f1 f2…`, `inspect project|sequence`, `render --seconds S --out f.png`, `describe <cmd>`, `commands`.
- Times are ticks (254 016 000 000/s); keyframe `time` = sequence time. `effects.addKeyframe` first, then `effects.setParam` with `time` per key.
- Text: `graphics.newText` (track index 0-based) → `graphics.set {clip, layer, props:{align, fill_color, tracking, shadow…, background_color…}}`; extra lines = more layers in the same clip.
- Transitions: `sequence.applyVideoTransition {clip, effect:"whip|iris_round|cross_zoom|cross_dissolve|push…", frames, edge:"in"}`.
- Transparent overlays: ProRes 4444 (`prores_ks -profile:v 4 -pix_fmt yuva444p10le`) composite correctly; render page `?mode=overlay` with `ALPHA=<dir>` in render.py.

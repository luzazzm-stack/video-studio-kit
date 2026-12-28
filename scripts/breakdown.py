# Gemini watches a reference video and writes a shot-by-shot JSON breakdown precise enough to rebuild its motion design.
# Usage: breakdown.py video.mp4 out.json
import sys, os, json, base64, subprocess, tempfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from keys import gemini_keys
KEYS = [k for _, k in gemini_keys()]
MODELS = ["gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3.5-flash"]
src, out = sys.argv[1], sys.argv[2]
proxy = os.path.join(tempfile.mkdtemp(), "v.mp4")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-vf", "scale='min(1280,iw)':-2", "-c:v", "libx264", "-crf", "24", "-preset", "fast",
                "-c:a", "aac", "-b:a", "128k", proxy], check=True)
PROMPT = """You are a senior motion designer reverse-engineering this ad so another designer can rebuild its motion design exactly (in HTML/CSS/JS rendered frame by frame).
Watch the whole video, frame by frame, including the audio. Output ONLY valid JSON (no markdown) with this structure:
{
 "summary": "one paragraph: concept, pacing, overall look",
 "format": {"aspect": "...", "duration_s": 0, "fps_feel": "..."},
 "style": {"background": "...", "palette_hex": ["#..."], "fonts": "look-alike font families and weights", "type_rules": "sizes relative to frame height, tracking, case, line-height",
           "materials": "glass/shadows/blur/grain/vignette/glow details", "recurring_motifs": ["..."]},
 "music_and_sound": {"bpm_estimate": 0, "music_feel": "...", "sfx": [{"t": 0.0, "sound": "whoosh/pop/click/etc", "synced_to": "what visual"}]},
 "shots": [
  {"id": 1, "start_s": 0.0, "end_s": 0.0,
   "layout": "exact composition: positions as % of frame, sizes, what is on screen, layering/z-order",
   "elements": [{"name": "...", "look": "shape/color/material/size", "enter": {"t": 0.0, "dur_s": 0.0, "from": "start state (position/scale/opacity/blur/rotation)", "easing": "e.g. expo-out / spring with overshoot ~8%"},
                 "during": "secondary motion while on screen (drift, parallax, float, shimmer)", "exit": {"t": 0.0, "dur_s": 0.0, "to": "end state", "easing": "..."}}],
   "camera": "virtual camera moves (push/pan/3D tilt, amounts, easing)",
   "text": [{"content": "...", "animation": "word-by-word/char/mask/blur-in, timing per unit, easing", "style": "size/weight/color"}],
   "transition_out": {"type": "exactly how this shot becomes the next (morph/match-cut/mask/zoom/whip), duration, easing", "detail": "..."},
   "why_it_works": "the craft detail that makes it feel premium"}
 ],
 "rebuild_tips": ["concrete, implementable techniques a coder must get right to match this quality"]
}
Use precise numbers (seconds, %, px at native resolution, degrees). Be exhaustive about motion and easing."""
body = {"contents": [{"parts": [{"text": PROMPT}, {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(open(proxy, "rb").read()).decode()}}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}
for m in MODELS:
    for key in KEYS:
        rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={key}", json.dumps(body).encode(), {"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(rq, timeout=900)); txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
            data = json.loads(txt); data["_model"] = m; data["_source"] = os.path.basename(src)
            json.dump(data, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("ok", m, len(data.get("shots", [])), "shots"); sys.exit(0)
        except Exception as e:
            print("fail", m, (e.read().decode()[:160] if hasattr(e, "read") else str(e)[:160]))
sys.exit(1)

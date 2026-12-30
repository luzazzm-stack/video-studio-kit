# Gemini watches a reference video and writes a shot-by-shot JSON breakdown precise enough to rebuild its motion design.
# Usage: breakdown.py video.mp4 out.json [--pay-ok 0.50]     free key and Flash model by default; the stronger Pro model is paid and needs --pay-ok
import sys, os, json, base64, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gemini import take_pay_ok, watch, seconds
A, PAY = take_pay_ok(sys.argv[1:])
if len(A) != 2: sys.exit("usage: breakdown.py video.mp4 out.json [--pay-ok 0.50]")
src, out = A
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
m, txt = watch([{"text": PROMPT}, {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(open(proxy, "rb").read()).decode()}}], seconds(proxy), PAY, responseMimeType="application/json")
try: data = json.loads(txt)
except ValueError:   # paid or not, never throw the answer away
    open(out + ".txt", "w", encoding="utf-8").write(txt); sys.exit(f"{m} did not answer with clean JSON, its text is in {out}.txt")
data["_model"] = m; data["_source"] = os.path.basename(src)
json.dump(data, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("ok", m, len(data.get("shots", [])), "shots")

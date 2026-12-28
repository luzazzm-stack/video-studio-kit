# Quality gate for a finished render. Usage: qa.py video.mp4 [outdir]
# Writes: contact sheet (2 fps), and prints: duration/resolution, blank/flat frames (std<6), audio peak/clipping/LUFS.
# Read the sheet yourself before showing the user. Blank frames, ghosting, cut-off text and dead endings are the usual failures.
import sys, os, subprocess, numpy as np
v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(v))
p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.split()
print("probe:", " ".join(p))
sheet = os.path.join(out, os.path.splitext(os.path.basename(v))[0] + "_sheet.jpg")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", v, "-vf", "fps=2,scale=160:-2,tile=12x6", "-frames:v", "1", sheet]); print("sheet:", sheet)
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", v, "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
d = np.frombuffer(raw, np.uint8)
if d.size:
    d = d.reshape(-1, 192 * 108).astype(float); sd = d.std(1)
    low = [round(i / 30, 2) for i, s in enumerate(sd) if s < 6]
    print(f"frames {len(sd)}; blank/flat frames: {low if low else 'none'}")
a = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", v, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
if "Integrated loudness" in a:
    I = a.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0].strip(); TP = a.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0].strip()
    print(f"audio: {I} LUFS, true peak {TP} dBFS (want about -14 LUFS, peak < -1)")
else: print("audio: none")

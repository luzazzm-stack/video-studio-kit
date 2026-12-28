# Find 3-4 free music candidates (Mixkit licence: free for commercial video, no attribution needed) and analyse them.
# Usage: python music_candidates.py OUTDIR [--mood uplifting] [--tag travel] [--pick "Just Keep Walking,Happy Times,Mountains"] [--window 30]
#   Lists the tracks on the Mixkit mood/tag pages (title -> id). With --pick, downloads those titles to OUTDIR,
#   runs beatgrid.py on each (tempo, best window start, drops) and writes OUTDIR/music.json.
#   Then make one VO+music preview per track with mix.py (--start = that track's "start") and let the USER pick.
import re, sys, os, json, argparse, subprocess, urllib.request
ap = argparse.ArgumentParser(); ap.add_argument("outdir"); ap.add_argument("--mood", default="uplifting"); ap.add_argument("--tag", default="")
ap.add_argument("--pick", default=""); ap.add_argument("--window", default="30"); a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
def page(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
urls = [f"https://mixkit.co/free-stock-music/mood/{a.mood}/"] + ([f"https://mixkit.co/free-stock-music/tag/{a.tag}/"] if a.tag else [])
tracks = {}
for u in urls:
    h = page(u)
    # the page carries a JSON-LD itemList: {"name": "...", "genre": "...", "duration": "PT1M42S", "url": ".../music/<id>/<id>.mp3"}
    for name, genre, dur, i in re.findall(r'"@type":"MusicRecording","name":"([^"]+)","genre":"([^"]*)".*?"duration":"([^"]*)","url":"https://assets\.mixkit\.co/music/(\d+)/', h):
        tracks.setdefault(name, i); print(f"{i:>6}  {name}  [{genre}, {dur[2:].lower()}]")
if not a.pick: sys.exit()
HERE = os.path.dirname(os.path.abspath(__file__)); res = {}
for name in [x.strip() for x in a.pick.split(",") if x.strip()]:
    i = tracks.get(name) or next((v for k, v in tracks.items() if k.lower() == name.lower()), None)
    if not i: print("not found:", name); continue
    f = os.path.join(a.outdir, re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + f"-{i}.mp3")
    urllib.request.urlretrieve(f"https://assets.mixkit.co/music/{i}/{i}.mp3", f)
    g = f[:-4] + ".grid.json"
    subprocess.run(["uv", "run", "-q", "--with", "librosa", "--with", "numpy", "python", os.path.join(HERE, "beatgrid.py"), f, g, "--window", a.window], check=True)
    d = json.load(open(g)); res[name] = {"file": f, "tempo": d.get("tempo"), "start": d.get("start"), "drops": d.get("drops")}
    print(name, res[name])
json.dump(res, open(os.path.join(a.outdir, "music.json"), "w"), indent=1)

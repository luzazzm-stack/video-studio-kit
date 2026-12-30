# Caption SEO from REAL search data: type seed phrases into an app's open search box on the phone and record
# the app's own autocomplete suggestions (what people actually type on TikTok / Instagram).
# Usage: open the app's search screen first, find the field centre with `phone.py SERIAL ui`, then:
#   python suggest.py SERIAL FIELD_X FIELD_Y out.json "sourdough bread" "bakery near me" ...
# TikTok search field ~ (300,116), Instagram ~ (320,99) on a 720-wide screen. Suggestions reflect the phone's country.
import subprocess, sys, time, re, json
S, FX, FY, OUT, *SEEDS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], *sys.argv[5:]
def sh(c): return subprocess.run(["adb", "-s", S, "shell", c], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30).stdout
def esc(s): return "".join("%s" if c == " " else ("\\" + c if c in "'\"()&;<>|`$*?#[]{}!~" else c) for c in s)
res = {}
for seed in SEEDS:
    sh(f"input tap {FX} {FY}"); time.sleep(.6)
    sh("input keyevent KEYCODE_MOVE_END"); sh("input keyevent " + " ".join(["67"] * 40)); time.sleep(.4)
    sh("input text " + esc(seed)); time.sleep(3)
    sh("uiautomator dump /sdcard/u.xml"); x = sh("cat /sdcard/u.xml"); items = []
    for m in re.finditer(r"<node [^>]*>", x):
        n = m.group(0); t = re.search(r' text="([^"]*)"', n); b = re.search(r'bounds="\[\d+,(\d+)\]', n)
        if t and b and t.group(1) and int(b.group(1)) > FY + 40 and t.group(1).lower() != seed and len(t.group(1)) < 80: items.append(t.group(1))
    res[seed] = [i for i in dict.fromkeys(items) if not i.startswith("Press and hold")][:12]
    print(seed, "->", res[seed], flush=True)
json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

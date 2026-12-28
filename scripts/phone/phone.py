# Drive an Android phone over ADB to post videos (Instagram Reels / TikTok) and read app search suggestions.
# Never restart the adb server; every call has a timeout. Works on Windows/macOS/Linux.
# Usage: python phone.py SERIAL <cmd> [args]
#   find                      list devices + mDNS (wireless) entries; then scan the LAN with `scan IP` if a port changed
#   scan 192.168.1.50         probe ports 30000-49999 for the phone's current wireless-debugging port (then `adb connect IP:PORT`)
#   shot NAME                 screenshot -> NAME.png + NAME_s.png (540 wide, for reading)
#   ui                        list visible texts / descriptions with bounds  (find what to tap)
#   tap X Y | key CODE | text "words"  (text: spaces and shell characters escaped)
#   push LOCAL /sdcard/DCIM/Camera/NAME  copy a file and make the gallery index it (scan_volume works on Android 11+)
# Tips learned: apps' pickers sort by file date -> put files in DCIM/Camera and `touch` them so they appear first;
#   the keyboard may auto-capitalise words while typing; read the field back with `ui` before posting.
import subprocess, sys, re, os, asyncio
def adb(serial, *a, t=30): return subprocess.run(["adb", "-s", serial, *a], capture_output=True, text=True, timeout=t).stdout
def esc(s): return "".join("%s" if c == " " else ("\\" + c if c in "'\"()&;<>|`$*?#[]{}!~" else c) for c in s)
def ui(serial):
    adb(serial, "shell", "uiautomator", "dump", "/sdcard/u.xml"); x = adb(serial, "shell", "cat", "/sdcard/u.xml")
    for m in re.finditer(r"<node [^>]*>", x):
        n = m.group(0); t = re.search(r' text="([^"]*)"', n); d = re.search(r'content-desc="([^"]*)"', n); b = re.search(r'bounds="([^"]*)"', n)
        t, d = (t.group(1) if t else ""), (d.group(1) if d else "")
        if t or d: print(t[:70], "|", d[:60], "|", b.group(1) if b else "")
async def _probe(ip, port):
    try: r, w = await asyncio.wait_for(asyncio.open_connection(ip, port), .6); w.close(); return port
    except Exception: return None
async def _scan(ip):
    ps, hits = list(range(30000, 50000)), []
    for i in range(0, len(ps), 2000): hits += [p for p in await asyncio.gather(*[_probe(ip, q) for q in ps[i:i + 2000]]) if p]
    return hits
if __name__ == "__main__":
    S, cmd, *a = sys.argv[1:] if len(sys.argv) > 2 else (None, sys.argv[1] if len(sys.argv) > 1 else "find")
    if cmd == "find" or S == "find":
        print(subprocess.run(["adb", "devices", "-l"], capture_output=True, text=True, timeout=15).stdout)
        print(subprocess.run(["adb", "mdns", "services"], capture_output=True, text=True, timeout=15).stdout)
    elif cmd == "scan": print(asyncio.run(_scan(a[0])))
    elif cmd == "shot":
        with open(a[0] + ".png", "wb") as f: f.write(subprocess.run(["adb", "-s", S, "exec-out", "screencap", "-p"], capture_output=True, timeout=30).stdout)
        try:
            from PIL import Image; im = Image.open(a[0] + ".png"); im.thumbnail((540, 1200)); im.save(a[0] + "_s.png")
        except ImportError: pass
    elif cmd == "ui": ui(S)
    elif cmd == "tap": adb(S, "shell", "input", "tap", a[0], a[1])
    elif cmd == "key": adb(S, "shell", "input", "keyevent", a[0])
    elif cmd == "text":
        s = " ".join(a)
        for k in range(0, len(s), 60): adb(S, "shell", "input text " + esc(s[k:k + 60]))
    elif cmd == "push":
        print(subprocess.run(["adb", "-s", S, "push", a[0], a[1]], capture_output=True, text=True, timeout=300).stdout.strip())
        adb(S, "shell", "touch " + a[1]); adb(S, "shell", "content call --uri content://media --method scan_volume --arg external_primary")
        print("indexed" if os.path.basename(a[1]) in adb(S, "shell", "content query --uri content://media/external/file --projection _display_name") else "check gallery")

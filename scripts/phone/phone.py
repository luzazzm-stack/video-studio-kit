# Drive an Android phone over ADB to post videos (Instagram Reels / TikTok) and read app search suggestions.
# Never restart the adb server; every call has a timeout. Works on Windows/macOS/Linux.
# Usage: python phone.py SERIAL <cmd> [args]     (find and scan need no SERIAL)
#   find                      list devices + mDNS (wireless) entries; then scan the LAN with `scan IP` if a port changed
#   scan 192.168.1.50         probe ports 30000-49999 for the phone's current wireless-debugging port (then `adb connect IP:PORT`)
#   shot NAME                 screenshot -> NAME.png + NAME_s.png (540 wide, for reading)
#   ui                        list visible texts / descriptions with bounds  (find what to tap)
#   tap X Y | key CODE | text "words"  (text: spaces and shell characters escaped)
#   push LOCAL /sdcard/DCIM/Camera/NAME  copy a file and make the gallery index it (scan_volume works on Android 11+)
# Tips learned: apps' pickers sort by file date -> put files in DCIM/Camera and `touch` them so they appear first;
#   the keyboard may auto-capitalise words while typing; read the field back with `ui` before posting.
import subprocess, sys, re, os, asyncio, shlex
def run(*a, t=30): return subprocess.run(["adb", *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=t)
def adb(serial, *a, t=30): return run("-s", serial, *a, t=t).stdout
NEED = {"shot": 1, "ui": 0, "tap": 2, "key": 1, "text": 1, "push": 2}
def usage(why): sys.exit(f"{why}\nusage: phone.py find | phone.py scan IP | phone.py SERIAL shot NAME | ui | tap X Y | key CODE | text \"words\" | push LOCAL /sdcard/DCIM/Camera/NAME")
def push(serial, src, dst):
    m = re.match(r"^[A-Za-z]:[\\/].*?([\\/](?:sdcard|storage)[\\/].*)$", dst); dst = m.group(1).replace("\\", "/") if m else dst   # Git Bash on Windows rewrites /sdcard/...
    if not os.path.isfile(src): sys.exit(f"push FAILED: there is no file {src}")
    if not dst.startswith("/"): sys.exit(f"push FAILED: {dst} is not a place on the phone, use /sdcard/DCIM/Camera/NAME")
    r = run("-s", serial, "push", src, dst, t=600)
    if r.returncode: sys.exit(f"push FAILED: {(r.stderr or r.stdout).strip()[-400:]}")
    q = shlex.quote(dst); size = adb(serial, "shell", f"stat -c %s {q}").strip()
    if size != str(os.path.getsize(src)): sys.exit(f"push FAILED: the file on the phone has {size or 'no'} bytes, here it has {os.path.getsize(src)}")
    adb(serial, "shell", f"touch {q}"); adb(serial, "shell", "content call --uri content://media --method scan_volume --arg external_primary")
    print(f"copied {dst} ({int(size)/1e6:.1f} MB),", "indexed" if f"_display_name={os.path.basename(dst)}" in adb(serial, "shell", "content query --uri content://media/external/file --projection _display_name") else "not in the gallery yet: check it there")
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
    A = sys.argv[1:] or ["find"]
    if A[0] in ("find", "scan"): S, cmd, a = None, A[0], A[1:]   # these two need no phone name
    elif len(A) > 1: S, cmd, *a = A
    else: usage(f"what should I do with {A[0]}?")
    if cmd in ("find", "scan") and S: a = a or [S]
    if cmd not in ("find", "scan") and (cmd not in NEED or len(a) < NEED[cmd]): usage(f"unknown or incomplete command: {' '.join(A[1:])}")
    if cmd == "find": print(run("devices", "-l", t=15).stdout); print(run("mdns", "services", t=15).stdout)
    elif cmd == "scan":
        if not a: usage("scan needs the IP address of the phone")
        ports = asyncio.run(_scan(a[0])); print(f"open ports on {a[0]}: {ports}" if ports else f"no open port on {a[0]}: is wireless debugging on, and is the phone on this Wi-Fi?"); sys.exit(0 if ports else 1)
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
    elif cmd == "push": push(S, a[0], a[1])

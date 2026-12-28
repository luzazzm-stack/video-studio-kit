# Type a multi-line caption into the focused field on the phone (Enter between lines). Usage: python type_text.py SERIAL caption.txt
# ASCII only works reliably (replace "·" with "-", no emoji). Read it back with `phone.py SERIAL ui` before posting.
import subprocess, sys, time
S, f = sys.argv[1], sys.argv[2]
txt = open(f, encoding="utf-8").read().rstrip("\n")
def run(c): subprocess.run(["adb", "-s", S, "shell", c], check=True, timeout=20)
def esc(s): return "".join("%s" if c == " " else ("\\" + c if c in "'\"()&;<>|`$*?#[]{}!~" else c) for c in s)
for i, line in enumerate(txt.split("\n")):
    if i: run("input keyevent 66"); time.sleep(0.3)
    for k in range(0, len(line), 60): run("input text " + esc(line[k:k + 60])); time.sleep(0.3)

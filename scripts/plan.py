# The plan of a film: which tool makes which shot, and which guide was opened for it.
#   plan.py new P                 writes P/PLAN.md to fill in (never overwrites) and remembers it as the current job
#   plan.py check P               PASS or FAIL: the script check is answered, and every shot has a tool, a reason, a second choice, a real guide and a join
#   plan.py remind                one line that points to the current plan (for a new chat, or after the chat was summarised)
#   plan.py done                  forget the current job
# P = project folder. Only Python, nothing to install. Exit code: 0 pass, 1 fail, 2 wrong use.
import re, sys, time
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
HOME = Path.home() / ".video-studio-kit"
NOW = HOME / "current-plan.txt"
COLS = ["#", "time", "what we see", "tool", "why this tool", "second choice", "guide", "taken from the guide", "layers", "join to the next shot", "state"]
SCRIPT = {"swap test": 20, "first line": 20, "why send it": 20, "facts from": 3}   # name -> shortest honest answer
LOOK = ["light", "camera", "colour", "texture", "movement"]
NEW = """# Plan: <name of the film>

**Read this file again after every summary of the chat, before every new step, and when the user complains.** Then open the guide of the step you are in (kit: {kit}, page `workflow/ROUTER.md`, section 6).

- Film in one sentence:
- Length, size, frames per second:
- The user said (word for word, newest last):
- Never do in this film:

## Script check (rules: `workflow/REVIEW.md` section 1; a video without a script still has a first picture and a reason to share it)
- Swap test (with another subject in the first line it breaks, because):
- First line (words or picture of the first 3 s, and why only this film can say it):
- Why send it (who would send it to whom):
- Facts from (source, or "no facts"):

## Look (the same for every tool, see `workflow/JOINING.md`)
- Light:
- Camera:
- Colour:
- Texture:
- Movement:

## Shots
Write "what we see" for all shots first. Choose the tools after that.

| {cols} |
|{line}|
| 1 | 0-3 s | | | | | | | none | | open |

One tool for all shots because:

## Choices and what was rejected (with the reason)
-
"""


def rows(t):
    out = []
    for l in t.splitlines():
        if not l.strip().startswith("|"): continue
        c = [x.replace("\\|", "|").strip() for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
        if c and c[0] == "#": continue
        if c and re.fullmatch(r"[\d.]+[a-z]?", c[0]): out.append(c)
    return out


def guide_ok(g):
    names = re.findall(r"[\w./-]+", g.replace("`", " "))
    names = [n.strip("./") for n in names if "/" in n or n.endswith(".md")]
    miss = []
    for n in names:
        places = [KIT / n, KIT / "workflow" / n, KIT / "workflow" / "types" / n, HOME / n, Path.home() / ".claude" / n]
        if not any(p.exists() for p in places): miss.append(n)
    return bool(names), miss


def tools_of(cell):
    parts = [p.strip().lower() for p in re.split(r"[+,&]|\band\b|\bover\b", cell) if p.strip()]
    return {re.split(r"[\s(/:]", p)[0] for p in parts}


def empty(x): return not x or re.fullmatch(r"[-–—.?<>\s]*|todo|tbd", x.lower()) is not None


def field(t, name):
    m = re.search(rf"(?im)^-?[ \t]*{re.escape(name)}[ \t]*(?:\([^\n]*?\))?[ \t]*:[ \t]*(.*)$", t)
    return m.group(1).strip() if m else ""


def check(f):
    if not f.exists(): return [f"no plan: run  plan.py new \"{f.parent}\""], []
    t = f.read_text(encoding="utf-8"); r = rows(t); bad, note = [], []
    if not r: return ["the shot table is empty"], []
    used = {}
    for i, c in enumerate(r):
        n = c[0]
        if len(c) != len(COLS): bad.append(f"shot {n}: {len(c)} columns, must be {len(COLS)}"); continue
        d = dict(zip(COLS, c))
        for k in ("what we see", "tool", "why this tool", "second choice", "guide", "taken from the guide"):
            if empty(d[k]): bad.append(f"shot {n}: \"{k}\" is empty")
        if i < len(r) - 1 and empty(d["join to the next shot"]): bad.append(f"shot {n}: how does it go into the next shot?")
        if not empty(d["guide"]):
            some, miss = guide_ok(d["guide"])
            if not some: bad.append(f"shot {n}: name the guide as a path, for example workflow/types/3d.md")
            for m in miss: bad.append(f"shot {n}: this guide does not exist: {m}")
        if not empty(d["tool"]):
            for x in tools_of(d["tool"]) | (tools_of(d["layers"]) if not empty(d["layers"]) and d["layers"].lower() != "none" else set()): used.setdefault(x, []).append(n)
            if d["tool"].strip().lower() == d["second choice"].strip().lower(): bad.append(f"shot {n}: the second choice is the same tool")
    same = {}
    for c in r:
        if len(c) == len(COLS) and not empty(c[7]): same.setdefault(c[7].lower(), []).append(c[0])
    for v in same.values():
        if len(v) > 2: bad.append(f"shots {', '.join(v)}: the same text in \"taken from the guide\": write what each shot really uses")
    if len(used) == 1 and len(r) > 2:
        why = field(t, "One tool for all shots because")
        if len(why) < 20: bad.append(f"all {len(r)} shots use {next(iter(used))}: write the real reason after \"One tool for all shots because:\", or choose again (ROUTER.md section 2)")
    if len(used) > 1:
        for k in LOOK:
            if empty(field(t, k)): bad.append(f"several tools, but the look has no \"{k.capitalize()}\" (JOINING.md section 1)")
    for k, n in SCRIPT.items():
        v = field(t, k)
        if empty(v) or len(v) < n: bad.append(f"script check: \"{k.capitalize()}\" has no real answer (REVIEW.md section 1)")
    note.append("tools: " + ", ".join(f"{k} ({len(v)})" for k, v in sorted(used.items(), key=lambda x: -len(x[1]))))
    return bad, note


def main(a):
    if len(a) >= 2 and a[0] == "new":
        p = Path(a[1]).expanduser(); f = p / "PLAN.md"; p.mkdir(parents=True, exist_ok=True)
        if f.exists(): print("already there, not changed:", f)
        else:
            f.write_text(NEW.format(kit=KIT, cols=" | ".join(COLS), line="|".join(["---"] * len(COLS))), encoding="utf-8"); print("fill in:", f)
        HOME.mkdir(exist_ok=True); NOW.write_text(str(f.resolve()), encoding="utf-8"); return 0
    if len(a) >= 2 and a[0] == "check":
        bad, note = check(Path(a[1]).expanduser() / "PLAN.md")
        for x in note: print(x)
        for x in bad: print("FAIL", x)
        print("PASS" if not bad else f"FAILED: {len(bad)} to fix"); return 1 if bad else 0
    if a[:1] == ["remind"]:
        if NOW.exists():
            f = Path(NOW.read_text(encoding="utf-8").strip())
            if f.exists() and time.time() - f.stat().st_mtime < 7 * 86400:
                print(f"Video job open. Before you go on, read {f} and section 6 of {KIT / 'workflow' / 'ROUTER.md'}, then the guide of the step you are in.")
        return 0
    if a[:1] == ["done"]:
        NOW.unlink(missing_ok=True); print("no current job"); return 0
    print(__doc__ or "usage: plan.py new P | check P | remind | done"); return 2


if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
    sys.exit(main(sys.argv[1:]))

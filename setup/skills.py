# Downloads the newest version of every skill in sources.json into ~/.video-studio-kit/skills (never into the kit). Needs git and internet.
#   python setup/skills.py             download what is missing or has a newer version (safe to run again = update)
#   python setup/skills.py --check     only show what is installed
# A skill is swapped in only when its new copy is complete; if a download fails, the old copy stays.
import json, os, re, shutil, stat, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = Path.home() / ".video-studio-kit" / "skills"
STATE = ROOT / "versions.json"
SOURCES = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))["skills"]
NAMES = [n for s in SOURCES for n in s["folders"]]
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}

def git(*a, cwd=None):
    r = subprocess.run(["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *a], cwd=cwd, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if r.returncode: raise RuntimeError((r.stderr.strip().splitlines() or ["git failed"])[-1])
    return r.stdout.strip()

def rmtree(p):
    def again(f, path, _): os.chmod(path, stat.S_IWRITE); f(path)  # git marks its files read-only on Windows
    if Path(p).exists(): shutil.rmtree(p, onerror=again)

def is_link(p): return os.path.lexists(p) and os.path.normcase(os.path.realpath(p)) != os.path.normcase(os.path.join(os.path.realpath(p.parent), p.name))

# ---- small changes the kit makes to the downloaded copy on this computer; each is skipped when the author changed that place
def swap(path, old, new):
    if not path.exists(): return False
    t = path.read_text(encoding="utf-8")
    if new in t: return True
    if old not in t: return False
    path.write_text(t.replace(old, new), encoding="utf-8", newline="\n"); return True

def fix_video_use(d):
    note = ("\n> **Kit note.** No ElevenLabs key and no upload: instead of `helpers/transcribe.py` run the kit's `scripts/transcribe_local.py <folder>` (free, offline Whisper, same file format). "
            "It gives one speaker label, no laughter tags, and can drop an \"um\": check doubtful cuts with `timeline_view.py`. No install needed: run every helper with "
            "`uv run -q --python 3.12 --with requests --with librosa --with matplotlib --with pillow --with numpy python helpers/<x>.py`, and set `PYTHONUTF8=1` first on Windows. "
            "ffmpeg needs subtitle support (`ffmpeg -filters` lists `subtitles`; on a Mac: `brew install ffmpeg-full` and put its bin folder first in PATH). The Manim skill is left out: overlays come from HyperFrames.\n")
    ok = swap(d / "SKILL.md", "\n# Video Use\n", "\n# Video Use\n" + note)
    ok &= swap(d / "helpers/render.py", 'str(subtitles_path.resolve()).replace(":"', 'subtitles_path.resolve().as_posix().replace(":"')
    ok &= swap(d / "helpers/grade.py", "metadata=print:file={metadata_path}", "metadata=print:file={str(metadata_path).replace(chr(92), '/').replace(':', chr(92) * 2 + ':')}")
    return ok

def fix_gsap(d):  # GreenSock ships several small skills; the kit uses them as one
    parts = []
    for n in ("core", "timeline", "plugins", "utils", "performance"):
        f = d / f"gsap-{n}" / "SKILL.md"
        if f.exists(): parts.append(f"<!-- gsap-{n} -->\n" + re.sub(r"\A---\n.*?\n---\n", "", f.read_text(encoding="utf-8").replace("\r\n", "\n"), flags=re.S).strip())
    if not parts: raise RuntimeError("gsap: the repo layout changed")
    for x in list(d.iterdir()):
        if x.name != "LICENSE": rmtree(x) if x.is_dir() else x.unlink()
    (d / "SKILL.md").write_text("---\nname: gsap\ndescription: Official GSAP skill - core tweens, timelines, plugins, utils and performance in one file. Use for any GSAP animation, timeline, plugin or easing.\nlicense: MIT\n---\n\n" + "\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")
    return True

def fix_claude_animation(d):  # its scripts import the library with a plain Windows path (C:\...), which Node refuses; make it a file URL
    ok = False
    for f in [*(d / "templates").glob("*.mjs"), *(d / "scripts").glob("*.mjs")]:
        t = f.read_text(encoding="utf-8")
        if "pathToFileURL" in t: ok = True; continue
        n = re.sub(r'await import\(path\.join\(LIB, ("[^"]+")\)\)', r'await import(pathToFileURL(path.join(LIB, \1)).href)', t)
        if n == t: continue
        n = n.replace('import { fileURLToPath } from "node:url";', 'import { fileURLToPath, pathToFileURL } from "node:url";') if 'import { fileURLToPath } from "node:url";' in n else 'import { pathToFileURL } from "node:url";\n' + n
        f.write_text(n, encoding="utf-8", newline="\n"); ok = True
    return ok

FIX = {"video-use": fix_video_use, "gsap": fix_gsap, "claude-animation": fix_claude_animation, "ai-video-director": lambda d: swap(d / "SKILL.md", "\nname: video\n", "\nname: ai-video-director\n"),
       "mesh-avatar-studio": lambda d: swap(d / "SKILL.md", "\nname: create-avatar\n", "\nname: mesh-avatar-studio\n")}  # "create-avatar" is too general a name

def fetch(src, state):
    out, names = [], []
    for n in src["folders"]:
        if is_link(ROOT / n): out.append(("OK", f"{n}: your own link, kept"))
        else: names.append(n)
    if not names: return out
    tmp = None
    try:
        head = git("ls-remote", src["repo"], "HEAD").split()[0]
        need = [n for n in names if state.get(n, {}).get("commit") != head or not (ROOT / n / "SKILL.md").exists()]
        out += [("OK", f"{n}: newest version already here") for n in names if n not in need]
        if not need: return out
        tmp = Path(tempfile.mkdtemp(prefix=".new-", dir=ROOT)); repo = tmp / "repo"
        git("clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", src["repo"], str(repo))
        only = src.get("only"); want = [f"/{x}" for x in only] if only else [f"/{src['folders'][n]}/" for n in need]
        want += [f"!/{x}" for x in src.get("skip", [])]  # "skip": big folders of the author that the kit leaves out
        git("sparse-checkout", "set", "--no-cone", *want, "/LICENSE*", cwd=repo); git("checkout", "-q", cwd=repo)
        head, date = git("log", "-1", "--format=%H %cs", cwd=repo).split()
        for n in need:
            a, b = repo / src["folders"][n], tmp / n
            if not a.is_dir(): out.append(("FAILED", f"{n}: folder {src['folders'][n]} is gone from {src['repo']}")); continue
            shutil.copytree(a, b, ignore=shutil.ignore_patterns(".git"))
            for lic in repo.glob("LICENSE*"):
                if not (b / lic.name).exists(): shutil.copy2(lic, b / lic.name)
            fixed = FIX[n](b) if n in FIX else True
            if not (b / "SKILL.md").exists(): out.append(("FAILED", f"{n}: no SKILL.md in the download")); continue
            old = tmp / (n + ".old")
            if (ROOT / n).exists(): (ROOT / n).rename(old)
            try: b.rename(ROOT / n)
            except OSError:
                if old.exists(): old.rename(ROOT / n)
                raise
            state[n] = {"repo": src["repo"], "commit": head, "date": date, "licence": src["licence"]}
            out.append(("INSTALLED", f"{n} ({date}, {head[:7]})"))
            if not fixed: out.append(("WARN", f"{n}: the author changed the file, so a kit change for it was skipped; see setup/skills.py"))
    except Exception as e:
        kept = [n for n in names if (ROOT / n / "SKILL.md").exists()]
        out += [("WARN" if n in kept else "FAILED", f"{n}: {str(e)[:160]}" + (" (old copy kept)" if n in kept else "")) for n in names if not any(n == m.split(" ")[0].rstrip(":") for _, m in out)]
    finally:
        if tmp: rmtree(tmp)
    return out

def main():
    try: state = json.loads(STATE.read_text(encoding="utf-8"))
    except Exception: state = {}
    if "--check" in sys.argv:
        missing = [n for n in NAMES if not (ROOT / n / "SKILL.md").exists()]
        for n in NAMES: print(f"{'MISSING' if n in missing else 'OK':<10}{n}  {state.get(n, {}).get('date', '')}")
        return 1 if missing else 0
    if not shutil.which("git"): print("FAILED    git is missing: run the main installer first"); return 1
    ROOT.mkdir(parents=True, exist_ok=True); bad = 0
    with ThreadPoolExecutor(4) as ex:
        for res in ex.map(lambda s: fetch(s, state), SOURCES):
            for st, msg in res: print(f"{st:<10}{msg}", flush=True); bad += st == "FAILED"
    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")
    return 1 if bad else 0

if __name__ == "__main__": sys.exit(main())

#!/usr/bin/env python3
"""video-studio-kit doctor: checks everything the kit needs and prints the exact fix for what is missing.

Stdlib only, Python 3.9+, Windows / macOS / Linux.
Usage:  python doctor.py [--json]
Exit code 0 when every REQUIRED check passes, else 1. Optional checks only ever WARN.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
HOME = Path.home()
IS_WIN = os.name == "nt"
IS_MAC = sys.platform == "darwin"
OS_KEY = "windows" if IS_WIN else ("macos" if IS_MAC else "linux")
OS_LABEL = {"windows": "Windows", "macos": "macOS", "linux": "Linux"}[OS_KEY]

NODE_MIN = (22, 12)
FFMPEG_MIN_MAJOR = 6
PY_MIN = (3, 10)
KOKORO_DIR = HOME / ".cache" / "kokoro"
KOKORO_BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
KOKORO_FILES = ("kokoro-v1.0.onnx", "voices-v1.0.bin")
KEYS_DIR = Path(os.environ.get("VS_KEYS_DIR") or (HOME / ".video-studio-kit" / "keys"))
KEY_NAMES = ("openrouter", "fal", "gemini", "gemini2", "nvidia")
SKILL_NAME = "video-studio-kit"

RESULTS = []


def run(cmd, timeout=20):
    """Run a command, return (returncode, text). Never raises; (None, '') if it could not run."""
    try:
        p = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=timeout)
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except Exception:
        return None, ""


def pick(win, mac, lin):
    """Pick the fix text for the current OS."""
    return {"windows": win, "macos": mac, "linux": lin}[OS_KEY]


def add(name, required, ok, detail, fix=""):
    """Record one check. required=False turns a failure into a WARN."""
    status = "OK" if ok else ("MISSING" if required else "WARN")
    RESULTS.append({"name": name, "required": bool(required), "status": status,
                    "detail": detail, "fix": "" if ok else fix})


def which_in(name, extra_dirs=()):
    """shutil.which, then a few well-known extra folders (so we can say 'installed but not on PATH')."""
    found = shutil.which(name)
    if found:
        return found, True
    for d in extra_dirs:
        for ext in ((".exe", ".cmd", "") if IS_WIN else ("",)):
            cand = Path(d) / (name + ext)
            if cand.is_file():
                return str(cand), False
    return None, False


def human_size(n):
    return "%.1f MB" % (n / 1048576.0)


# ---------------------------------------------------------------- individual checks

def check_node():
    fix = pick("winget install --id OpenJS.NodeJS.LTS -e --accept-source-agreements --accept-package-agreements",
               "brew install node",
               "curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt-get install -y nodejs")
    path = shutil.which("node")
    if not path:
        add("node >= 22.12", True, False, "node not found", fix)
        return
    rc, out = run([path, "-v"])
    m = re.match(r"v?(\d+)\.(\d+)", out or "")
    if not m:
        add("node >= 22.12", True, False, "could not read version from `node -v`", fix)
        return
    ver = (int(m.group(1)), int(m.group(2)))
    add("node >= 22.12", True, ver >= NODE_MIN,
        "%s (%s)%s" % (out.splitlines()[0], path, "" if ver >= NODE_MIN else " - too old, need >= 22.12"), fix)


def check_npx():
    path = shutil.which("npx")
    fix = pick("winget install --id OpenJS.NodeJS.LTS -e (npx ships with Node)",
               "brew install node (npx ships with Node)",
               "sudo apt-get install -y nodejs npm (or install Node 22 via NodeSource / nvm)")
    add("npx", True, bool(path), path or "npx not found", fix)


def check_ffmpeg():
    fix = pick("winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements",
               "brew install ffmpeg",
               "sudo apt-get install -y ffmpeg   (if apt gives < 6: static build from https://johnvansickle.com/ffmpeg/ into ~/.local/bin)")
    path = shutil.which("ffmpeg")
    if not path:
        add("ffmpeg >= 6", True, False, "ffmpeg not found", fix)
    else:
        rc, out = run([path, "-version"])
        first = out.splitlines()[0] if out else ""
        m = re.match(r"ffmpeg version\s+[nN]?(\d+)(?:\.(\d+))?", first)
        if m:
            major = int(m.group(1))
            ok = major >= FFMPEG_MIN_MAJOR
            tok = first.split()[2] if len(first.split()) > 2 else first
            add("ffmpeg >= 6", True, ok, "%s (%s)%s" % (tok, path, "" if ok else " - too old, need major >= 6"), fix)
        elif first:
            add("ffmpeg >= 6", True, True, "git/dev build, version not parsed (%s)" % path)
        else:
            add("ffmpeg >= 6", True, False, "ffmpeg found at %s but would not run" % path, fix)
    probe = shutil.which("ffprobe")
    add("ffprobe", True, bool(probe), probe or "ffprobe not found (it ships with ffmpeg)", fix)


def check_python():
    fix = pick("winget install --id Python.Python.3.12 -e --accept-source-agreements --accept-package-agreements",
               "brew install python@3.12",
               "sudo apt-get install -y python3   (or: uv python install 3.12)")
    cur = sys.version_info[:3]
    if cur[:2] >= PY_MIN:
        add("python >= 3.10", True, True, "%d.%d.%d (%s)" % (cur[0], cur[1], cur[2], sys.executable))
        return
    cands = []
    for n in ("python3.13", "python3.12", "python3.11", "python3.10", "python3", "python"):
        w = shutil.which(n)
        if w:
            cands.append([w])
    if IS_WIN and shutil.which("py"):
        cands += [["py", "-3.12"], ["py", "-3"]]
    uv = shutil.which("uv")
    if uv:
        rc, out = run([uv, "python", "find", "3.12"])
        if rc == 0 and out:
            cands.append([out.splitlines()[-1].strip()])
    for c in cands:
        rc, out = run(c + ["-c", "import sys;print('%d.%d.%d' % sys.version_info[:3])"])
        m = re.match(r"(\d+)\.(\d+)\.(\d+)", out or "")
        if rc == 0 and m and (int(m.group(1)), int(m.group(2))) >= PY_MIN:
            add("python >= 3.10", True, True, "%s (%s)" % (out.splitlines()[0], " ".join(c)))
            return
    add("python >= 3.10", True, False,
        "running interpreter is %d.%d and no newer python found" % cur[:2], fix)


def check_uv():
    fix = pick("winget install --id astral-sh.uv -e --accept-source-agreements --accept-package-agreements",
               "brew install uv",
               "curl -LsSf https://astral.sh/uv/install.sh | sh")
    path, on_path = which_in("uv", [HOME / ".local" / "bin", HOME / ".cargo" / "bin"])
    if not path:
        add("uv", True, False, "uv not found", fix)
        return
    if not on_path:
        add("uv", True, False, "found at %s but that folder is not on PATH (open a new terminal)" % path, fix)
        return
    rc, out = run([path, "--version"])
    add("uv", True, True, "%s (%s)" % (out.splitlines()[0] if out else "version unknown", path))


def check_edge_tts():
    fix = "uv tool install edge-tts   (then: uv tool update-shell, and open a new terminal)"
    path = shutil.which("edge-tts")
    if path:
        add("edge-tts on PATH", True, True, path)
        return
    uv = shutil.which("uv")
    if uv:
        rc, out = run([uv, "tool", "dir", "--bin"])
        if rc == 0 and out:
            d = out.splitlines()[-1].strip()
            hit, _ = which_in("edge-tts", [d])
            if hit:
                add("edge-tts on PATH", True, False,
                    "installed at %s but %s is not on PATH" % (hit, d), "uv tool update-shell   (then open a new terminal)")
                return
    add("edge-tts on PATH", True, False, "edge-tts not found", fix)


def check_kokoro():
    for name in KOKORO_FILES:
        p = KOKORO_DIR / name
        size = p.stat().st_size if p.is_file() else -1
        ok = size > 20971520  # full voices-v1.0.bin is ~27 MB; trimmed copies lack voices
        if IS_WIN:
            fix = ('New-Item -ItemType Directory -Force "$HOME\\.cache\\kokoro" | Out-Null; '
                   'curl.exe -L --retry 3 -o "$HOME\\.cache\\kokoro\\%s" %s%s' % (name, KOKORO_BASE, name))
        else:
            fix = "mkdir -p ~/.cache/kokoro && curl -L --retry 3 -o ~/.cache/kokoro/%s %s%s" % (name, KOKORO_BASE, name)
        if ok:
            detail = "%s (%s)" % (p, human_size(size))
        elif size >= 0:
            detail = "%s is only %s - download looks incomplete" % (p, human_size(size))
        else:
            detail = "%s not found" % p
        add("kokoro " + name, True, ok, detail, fix)


def find_chrome():
    if IS_WIN:
        roots = [os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), os.environ.get("LOCALAPPDATA")]
        for r in roots:
            if r:
                p = Path(r) / "Google" / "Chrome" / "Application" / "chrome.exe"
                if p.is_file():
                    return str(p)
        return None
    if IS_MAC:
        for p in (Path("/Applications/Google Chrome.app"), HOME / "Applications" / "Google Chrome.app"):
            if p.exists():
                return str(p)
        return None
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        w = shutil.which(n)
        if w:
            return w
    return None


def check_chrome():
    fix = pick("winget install --id Google.Chrome -e --accept-source-agreements --accept-package-agreements",
               "brew install --cask google-chrome",
               "curl -fsSLO https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && "
               "sudo apt-get install -y ./google-chrome-stable_current_amd64.deb   (arm64: sudo apt-get install -y chromium)")
    p = find_chrome()
    add("Chrome / Chromium", True, bool(p), p or "Chrome not found", fix)


def check_playwright():
    mod = KIT / "tools" / "node_modules" / "playwright-core"
    ok = mod.is_dir()
    detail = str(mod)
    if ok:
        try:
            detail += " (v%s)" % json.loads((mod / "package.json").read_text(encoding="utf-8")).get("version", "?")
        except Exception:
            pass
    else:
        detail += " not found"
    tools = str(KIT / "tools")
    fix = 'npm install --prefix "%s" playwright-core@latest   (create "%s%spackage.json" containing {"private":true} first)' % (
        tools, tools, os.sep)
    add("tools/playwright-core", True, ok, detail, fix)


def same_path(a, b):
    try:
        return os.path.normcase(os.path.realpath(str(a))) == os.path.normcase(os.path.realpath(str(b)))
    except Exception:
        return False


def check_skill_link(label, root, required):
    link = root / SKILL_NAME
    exists = link.exists()  # follows links; a dangling link counts as missing
    if exists:
        real = os.path.realpath(str(link))
        if same_path(link, KIT):
            detail = "%s -> this kit" % link
        elif os.path.normcase(real) != os.path.normcase(os.path.abspath(str(link))):
            detail = "%s -> %s (a different kit folder)" % (link, real)
        else:
            detail = "%s (real folder, not a link)" % link
        add("skills linked: " + label, required, True, detail)
        return
    if IS_WIN:
        fix = ('New-Item -ItemType Directory -Force "%s" | Out-Null; '
               'New-Item -ItemType Junction -Path "%s" -Target "%s"' % (root, link, KIT))
    else:
        fix = 'mkdir -p "%s" && ln -sfn "%s" "%s"' % (root, KIT, link)
    fix += "   (or re-run the installer)"
    detail = "%s not found" % link
    if not required:
        detail += " (opencode not installed: no ~/.config/opencode)"
    add("skills linked: " + label, required, False, detail, fix)


def check_skills():
    check_skill_link("Claude Code", HOME / ".claude" / "skills", True)
    oc_root = HOME / ".config" / "opencode"
    check_skill_link("opencode", oc_root / "skills", oc_root.exists())


def check_downloaded_skills():
    sys.path.insert(0, str(KIT / "setup"))
    import skills
    gone = [n for n in skills.NAMES if not (skills.ROOT / n / "SKILL.md").exists()]
    add("downloaded skills", True, not gone, "missing: " + ", ".join(gone) if gone else "%d in %s" % (len(skills.NAMES), skills.ROOT), 'python "%s"' % (KIT / "setup" / "skills.py"))


def check_adb():
    fix = pick("winget install --id Google.PlatformTools -e",
               "brew install --cask android-platform-tools",
               "sudo apt-get install -y adb")
    extra = []
    if IS_WIN:
        la = os.environ.get("LOCALAPPDATA")
        if la:
            extra.append(Path(la) / "Android" / "Sdk" / "platform-tools")
    path, on_path = which_in("adb", extra)
    if path and on_path:
        add("adb (phone posting)", False, True, path)
    elif path:
        add("adb (phone posting)", False, False, "found at %s but not on PATH" % path, "add its folder to PATH")
    else:
        add("adb (phone posting)", False, False, "adb not found (only needed to post videos to a phone)", fix)


def find_blender():
    hits = [shutil.which("blender")] + [str(p) for p in Path("C:/Program Files/Blender Foundation").glob("*/blender.exe")][::-1] if IS_WIN else [shutil.which("blender"), "/Applications/Blender.app/Contents/MacOS/Blender"]
    return next((h for h in hits if h and Path(h).exists()), None)


def check_extra_tools():
    for cmd, what in (("crv", "watch reference videos"), ("earshot", "listen to sound")):
        path = shutil.which(cmd)
        add("%s (%s)" % (cmd, what), False, bool(path), path or "not found", "python setup/tools.py")
    ca = HOME / ".video-studio-kit" / "skills" / "claude-animation"
    if (ca / "SKILL.md").exists(): add("claude-animation library (storybook animation in code)", False, (ca / "node_modules").exists(), "installed" if (ca / "node_modules").exists() else "not installed (only for that skill)", "python setup/tools.py --animation")
    b = find_blender()
    add("Blender (real 3D)", False, bool(b), b or "not found (only for 3D scenes)", "python setup/tools.py --blender")
    rc, out = run(["ffmpeg", "-hide_banner", "-filters"])
    add("ffmpeg can burn subtitles", False, " subtitles " in out, "yes" if " subtitles " in out else "this ffmpeg build has no 'subtitles' filter",
        pick("winget install --id Gyan.FFmpeg -e", "brew install ffmpeg-full, then put $(brew --prefix ffmpeg-full)/bin first in PATH", "sudo apt-get install -y ffmpeg"))


def check_git():
    fix = pick("winget install --id Git.Git -e", "brew install git", "sudo apt-get install -y git")
    path = shutil.which("git")
    add("git (downloads the skills)", True, bool(path), path or "git not found", fix)


def check_keys():
    present, absent = [], []
    for k in KEY_NAMES:
        p = KEYS_DIR / (k + ".txt")
        try:
            has = p.is_file() and p.stat().st_size > 0
        except OSError:
            has = False
        (present if has else absent).append(k)
    main = [k for k in ("openrouter", "fal", "gemini", "nvidia") if k in present]
    detail = "present: %s | absent: %s | folder: %s" % (", ".join(present) or "none", ", ".join(absent) or "none", KEYS_DIR)
    fix = "put one-line key files (%s) in %s - optional, never commit them" % (
        ", ".join(k + ".txt" for k in KEY_NAMES), KEYS_DIR)
    add("API keys (optional)", False, bool(main), detail, fix)


def telemetry_state():
    """Return (ok, detail) for HYPERFRAMES_NO_TELEMETRY."""
    if os.environ.get("HYPERFRAMES_NO_TELEMETRY", "").strip().lower() in ("1", "true", "yes"):
        return True, "HYPERFRAMES_NO_TELEMETRY=%s" % os.environ["HYPERFRAMES_NO_TELEMETRY"]
    if IS_WIN:
        try:
            import winreg  # noqa: WPS433 (Windows only)
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                val, _ = winreg.QueryValueEx(k, "HYPERFRAMES_NO_TELEMETRY")
            if str(val).strip() == "1":
                return False, "set for the user but not in this terminal yet (open a new terminal)"
        except Exception:
            pass
    else:
        for rc in (HOME / ".zshrc", HOME / ".bashrc", HOME / ".bash_profile", HOME / ".profile"):
            try:
                if rc.is_file() and "HYPERFRAMES_NO_TELEMETRY" in rc.read_text(encoding="utf-8", errors="replace"):
                    return False, "exported in %s but not in this shell yet (open a new terminal)" % rc
            except OSError:
                pass
    return False, "HYPERFRAMES_NO_TELEMETRY not set"


def check_telemetry():
    ok, detail = telemetry_state()
    fix = pick("[Environment]::SetEnvironmentVariable('HYPERFRAMES_NO_TELEMETRY','1','User')",
               "echo 'export HYPERFRAMES_NO_TELEMETRY=1' >> ~/.zshrc",
               "echo 'export HYPERFRAMES_NO_TELEMETRY=1' >> ~/.bashrc")
    add("HYPERFRAMES_NO_TELEMETRY", False, ok, detail, fix)


# ---------------------------------------------------------------- output

def installer_hint():
    if IS_WIN:
        return 'powershell -NoProfile -ExecutionPolicy Bypass -File "%s"' % (KIT / "setup" / "install.ps1")
    return 'bash "%s"' % (KIT / "setup" / "install.sh")


def print_table():
    rows = [("STATUS", "LEVEL", "CHECK", "DETAIL")]
    for r in RESULTS:
        rows.append((r["status"], "required" if r["required"] else "optional", r["name"], r["detail"]))
    w = [max(len(row[i]) for row in rows) for i in range(3)]
    print("video-studio-kit doctor")
    print("kit : %s" % KIT)
    print("os  : %s, Python %s" % (OS_LABEL, ".".join(str(x) for x in sys.version_info[:3])))
    print("")
    for i, row in enumerate(rows):
        print("%-*s  %-*s  %-*s  %s" % (w[0], row[0], w[1], row[1], w[2], row[2], row[3]))
        if i == 0:
            print("%s  %s  %s  %s" % ("-" * w[0], "-" * w[1], "-" * w[2], "-" * 6))
            continue
        fix = RESULTS[i - 1]["fix"]
        if fix:
            print("%s  fix: %s" % (" " * w[0], fix))


def main():
    as_json = "--json" in sys.argv[1:]
    for fn in (check_node, check_npx, check_ffmpeg, check_python, check_uv, check_edge_tts, check_kokoro,
               check_chrome, check_playwright, check_skills, check_downloaded_skills, check_adb, check_git, check_extra_tools, check_keys, check_telemetry):
        try:
            fn()
        except Exception as e:  # a broken check must never crash the doctor
            add(fn.__name__.replace("check_", ""), False, False, "check crashed: %s" % e)
    missing = [r for r in RESULTS if r["required"] and r["status"] != "OK"]
    warns = [r for r in RESULTS if r["status"] == "WARN"]
    code = 0 if not missing else 1
    try:
        sys.stdout.reconfigure(errors="replace")  # odd console encodings must not crash printing
    except Exception:
        pass
    if as_json:
        print(json.dumps({"kit": str(KIT), "os": OS_KEY, "ok": code == 0, "required_missing": len(missing),
                          "warnings": len(warns), "checks": RESULTS}, indent=2))
        return code
    print_table()
    print("")
    if missing:
        print("RESULT: %d required check(s) MISSING, %d warning(s). Fix the lines above, or run the installer:" % (
            len(missing), len(warns)))
        print("  %s" % installer_hint())
    else:
        print("RESULT: all required checks passed (%d warning(s))." % len(warns))
    return code


if __name__ == "__main__":
    sys.exit(main())

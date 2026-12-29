# Installs the kit's extra tools on THIS computer (Windows, macOS, Linux). Called by install.ps1 / install.sh; safe to run again.
#   python setup/tools.py             crv (watch reference videos) + earshot (listen to sound), about 2 GB with their models
#   python setup/tools.py --update    get the newest version of both
#   python setup/tools.py --blender   also Blender (real 3D), about 1 GB
#   python setup/tools.py --animation       only: the one library the claude-animation skill needs (Node, a few MB)
#   python setup/tools.py --animation-base  only: the Claude Animation Base starter project (Node, about 60 MB)
import platform, shutil, subprocess, sys
from pathlib import Path
CRV = "claude-real-video[whisper] @ git+https://github.com/HUANGCHIHHUNGLeo/claude-real-video"
EAR = "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
failed = 0

def say(status, text):
    global failed; failed += status == "FAILED"; print(f"{status:<10}{text}", flush=True)

def tool(cmd, spec, what):
    new = "--update" in sys.argv
    if shutil.which(cmd) and not new: return say("OK", f"{cmd} already installed ({what})")
    print(f"          installing {cmd} (a few minutes) ...", flush=True)
    r = subprocess.run([shutil.which("uv") or "uv", "tool", "install", "-q", "--python", "3.12", *(["--force", "--refresh"] if new else []), spec])
    say("INSTALLED" if r.returncode == 0 else "FAILED", f"{cmd} ({what})")

def blender():
    sys.path.insert(0, __file__.rsplit("tools.py", 1)[0]); from doctor import find_blender
    if find_blender(): return say("OK", "Blender already installed")
    cmd = {"Windows": ["winget", "install", "--id", "BlenderFoundation.Blender", "-e", "--silent", "--accept-package-agreements", "--accept-source-agreements"],
           "Darwin": ["brew", "install", "--cask", "blender"]}.get(platform.system(), ["sudo", "snap", "install", "blender", "--classic"])
    if not shutil.which(cmd[0]): return say("FAILED", f"Blender: {cmd[0]} not found, install it from blender.org")
    subprocess.run(cmd); say("INSTALLED" if find_blender() else "FAILED", "Blender")

HOME = Path.home() / ".video-studio-kit"

def npm(*args, cwd):
    exe = shutil.which("npm")
    if not exe: return say("FAILED", "npm is missing: run the main installer first (it installs Node)")
    r = subprocess.run([exe, *args, "--no-audit", "--no-fund"], cwd=cwd)
    return r.returncode == 0

def animation():  # the skill is downloaded by setup/skills.py; its only dependency is installed inside its folder (a skills update removes it: run this again)
    d = HOME / "skills" / "claude-animation"
    if not (d / "SKILL.md").exists(): return say("FAILED", "claude-animation skill is not downloaded: run python setup/skills.py first")
    say("INSTALLED" if npm("install", cwd=d) else "FAILED", "claude-animation (npm install in " + str(d) + ")")

def animation_base():  # a starter project, not a skill: a copy of the author's repo that you open and run
    d = HOME / "tools" / "claude-animation-base"
    if not shutil.which("git"): return say("FAILED", "git is missing: run the main installer first")
    if d.exists(): r = subprocess.run(["git", "pull", "-q", "--ff-only"], cwd=d)
    else: d.parent.mkdir(parents=True, exist_ok=True); r = subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/JohnHeibel/ClaudeAnimationBase", str(d)])
    if r.returncode: return say("FAILED", "claude-animation-base: git failed")
    say("INSTALLED" if npm("ci", "--ignore-scripts", cwd=d) else "FAILED", "claude-animation-base in " + str(d) + " (render with --chrome=<a Chromium path>, see workflow/TOOLS.md)")

if {"--animation", "--animation-base"} & set(sys.argv):  # these two are optional extras: they run alone
    if "--animation" in sys.argv: animation()
    if "--animation-base" in sys.argv: animation_base()
    sys.exit(1 if failed else 0)
if not shutil.which("uv"): say("FAILED", "uv is missing: run the main installer first"); sys.exit(1)
tool("crv", CRV, "watch reference videos"); tool("earshot", EAR, "listen to sound")
if shutil.which("earshot"):
    r = subprocess.run(["earshot", "doctor", "--fetch"], capture_output=True, text=True); say("OK" if r.returncode == 0 else "WARN", "earshot listening models (about 1.1 GB, once)")
if "--blender" in sys.argv: blender()
sys.exit(1 if failed else 0)

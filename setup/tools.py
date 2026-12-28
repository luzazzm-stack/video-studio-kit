# Installs the kit's extra tools on THIS computer (Windows, macOS, Linux). Called by install.ps1 / install.sh; safe to run again.
#   python setup/tools.py             crv (watch reference videos) + earshot (listen to sound), about 2 GB with their models
#   python setup/tools.py --update    get the newest version of both
#   python setup/tools.py --blender   also Blender (real 3D), about 1 GB
import platform, shutil, subprocess, sys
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

if not shutil.which("uv"): say("FAILED", "uv is missing: run the main installer first"); sys.exit(1)
tool("crv", CRV, "watch reference videos"); tool("earshot", EAR, "listen to sound")
if shutil.which("earshot"):
    r = subprocess.run(["earshot", "doctor", "--fetch"], capture_output=True, text=True); say("OK" if r.returncode == 0 else "WARN", "earshot listening models (about 1.1 GB, once)")
if "--blender" in sys.argv: blender()
sys.exit(1 if failed else 0)

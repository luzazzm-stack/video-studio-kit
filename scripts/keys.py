# Shared API-key loader. Keys live as one-line text files; never print them.
# Override the folder with env VS_KEYS_DIR.
import os
DIR = os.environ.get("VS_KEYS_DIR", os.path.join(os.path.expanduser("~"), ".video-studio-kit", "keys"))
def key(name):
    p = os.path.join(DIR, name + ".txt")
    return open(p).read().strip() if os.path.exists(p) else None
def gemini_keys():
    """Free-tier key first, paid key second (use the paid one only after the user said yes)."""
    return [(t, k) for t, k in (("free", key("gemini2")), ("paid", key("gemini"))) if k]
NVIDIA = lambda: key("nvidia")
OPENROUTER = lambda: key("openrouter")

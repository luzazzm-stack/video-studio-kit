# Shared API-key loader. Keys live as one-line text files; never print them.
# Override the folder with env VS_KEYS_DIR.
import os
DIR = os.environ.get("VS_KEYS_DIR", os.path.join(os.path.expanduser("~"), ".video-studio-kit", "keys"))
def key(name):
    p = os.path.join(DIR, name + ".txt")
    return open(p).read().strip() if os.path.exists(p) else None
def gemini_free():
    """The free-tier key. Costs nothing, but Google may use what you send to improve its products: no private client material."""
    return key("gemini2")
def gemini_paid():
    """The paid key. Every call costs money: only after the price was shown and the user said yes (--pay-ok)."""
    return key("gemini")
NVIDIA = lambda: key("nvidia")
OPENROUTER = lambda: key("openrouter")

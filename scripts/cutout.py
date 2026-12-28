# Background removal with BiRefNet (rembg). Usage: cutout.py name [name2 ...]  reads name.png -> name_cut.png (cropped).
# Heavy (~1 GB model, slow on CPU): on a weak computer do a few pictures at a time.
import sys
from rembg import remove, new_session
from PIL import Image
s = new_session("birefnet-general")
for n in sys.argv[1:]:
    im = Image.open(n + ".png").convert("RGB"); out = remove(im, session=s, post_process_mask=True)
    bb = out.getbbox(); out = out.crop(bb); out.save(n + "_cut.png"); print(n, out.size)

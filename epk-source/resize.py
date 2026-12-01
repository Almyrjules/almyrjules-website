"""Copies site photos into epk-source/img at print-friendly sizes so the PDF stays small."""
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "..", "public", "images")
out = os.path.join(here, "img")
os.makedirs(out, exist_ok=True)
SIZES = {
    "portrait-studio": 1100, "portrait-chair": 900, "live-club-1": 1400,
    "band-group": 1400, "live-festival-1": 1400, "portrait-noir": 700,
    "portrait-press": 700, "cover-essentials-vol-1": 800, "cover-starlight": 600,
}
for name, width in SIZES.items():
    im = Image.open(os.path.join(src, f"{name}.jpg")).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(os.path.join(out, f"{name}.jpg"), quality=82, optimize=True, progressive=True)

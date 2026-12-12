"""Make web-sized copies of the photos in originals/ for the published site.

- Applies EXIF rotation, then strips all metadata (some originals contain GPS location).
- Writes two sizes per photo into docs/images/: <name>-1200.jpg (tiles) and <name>-2000.jpg (viewer).

Usage:  python3 tools/build_images.py
Re-run after adding a new photo to originals/.
"""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "originals"
OUT = ROOT / "docs" / "images"
SIZES = (1200, 2000)

OUT.mkdir(parents=True, exist_ok=True)
for src in sorted(SRC.glob("*.jp*g")):
    stem = src.stem.replace("originals_", "photo-")
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        for size in SIZES:
            dest = OUT / f"{stem}-{size}.jpg"
            copy = im.copy()
            copy.thumbnail((size, size), Image.LANCZOS)
            copy.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
    print("ok", src.name)

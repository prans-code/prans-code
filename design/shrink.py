"""Shrink the card pictures in assets/ to 255 colours plus clear corners. Run after render.mjs."""
from pathlib import Path

from PIL import Image

for p in sorted((Path(__file__).resolve().parent.parent / "assets").glob("*.png")):
    im = Image.open(p).convert("RGBA")
    q = im.convert("RGB").quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
    q.putpalette((q.getpalette() + [255] * 768)[:768])   # entry 255 is the clear corner
    q.paste(255, mask=im.getchannel("A").point(lambda a: 255 if a < 128 else 0))
    before = p.stat().st_size
    q.save(p, optimize=True, transparency=255)
    print(f"{p.name}: {before // 1024} KB to {p.stat().st_size // 1024} KB")

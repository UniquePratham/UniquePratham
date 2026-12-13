"""Crop the prepared portrait to the exact aspect ratios the cards need.

Source is photo.png (already darkened and tinted), so no treatment is
re-applied here - doing so would double-darken it.
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "photo.png")

im = Image.open(SRC).convert("RGB")
W, H = im.size
print("source:", W, H)


def crop_aspect(tw, th, head_bias=0.08):
    ar = tw / th
    if W / H > ar:
        nw = int(H * ar)
        x0 = (W - nw) // 2
        box = (x0, 0, x0 + nw, H)
    else:
        nh = int(W / ar)
        y0 = int((H - nh) * head_bias)
        box = (0, y0, W, y0 + nh)
    return im.crop(box)


TARGETS = [
    ("photo-portrait", 375, 500),
    ("photo-tall", 267, 356),
    ("photo-square", 230, 230),
    ("photo-card", 300, 300),
]

for name, tw, th in TARGETS:
    c = crop_aspect(tw, th)
    c = c.resize((tw * 2, th * 2), Image.LANCZOS)
    out = os.path.join(HERE, f"{name}.jpg")
    c.save(out, "JPEG", quality=86, optimize=True, progressive=True)
    print(f"{name}.jpg  {c.size[0]}x{c.size[1]}  {os.path.getsize(out)//1024} KB")

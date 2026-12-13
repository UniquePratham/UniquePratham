"""Prepare the portrait: crop, darken and tint so it sits inside the dark card."""
import os
from PIL import Image, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "WhatsApp Image 2026-12-14 at 02.05.12 (1).jpeg")

im = Image.open(SRC).convert("RGB")
W, H = im.size

left, right = int(W * 0.16), int(W * 0.86)
top, bottom = int(H * 0.06), int(H * 0.98)
crop = im.crop((left, top, right, bottom))

tw, th = 900, 1200
cw, ch = crop.size
scale = max(tw / cw, th / ch)
nw, nh = int(cw * scale), int(ch * scale)
crop = crop.resize((nw, nh), Image.LANCZOS)
ox = (nw - tw) // 2
oy = int((nh - th) * 0.18)
crop = crop.crop((ox, oy, ox + tw, oy + th))

crop = ImageEnhance.Brightness(crop).enhance(0.62)
crop = ImageEnhance.Contrast(crop).enhance(1.12)
crop = ImageEnhance.Color(crop).enhance(0.72)

tint = Image.new("RGB", crop.size, (10, 26, 46))
crop = Image.blend(crop, tint, 0.22)

crop.save(os.path.join(HERE, "photo.png"), "PNG", optimize=True)
print("wrote photo.png", os.path.getsize(os.path.join(HERE, "photo.png")) // 1024, "KB")

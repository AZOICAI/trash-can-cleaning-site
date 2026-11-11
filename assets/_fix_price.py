from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

src = Path(r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets\flyer-front-original-15.png")
im = Image.open(src).convert("RGBA")
W, H = im.size
px = im.load()

# Sample dark green from offer bar
offer_y = int(H * 0.78)
green = px[W // 2, offer_y][:3] + (255,)

# Cover only the big price line (keep "With Monthly Signup")
y0, y1 = int(H * 0.735), int(H * 0.805)
x0, x1 = int(W * 0.06), int(W * 0.94)

d = ImageDraw.Draw(im)
d.rectangle([x0, y0, x1, y1], fill=green)

text = "$20 FIRST CLEAN"
size = int(H * 0.055)
font = None
while size > 20:
    font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", size=size)
    bb = d.textbbox((0, 0), text, font=font)
    if bb[2] - bb[0] <= W * 0.88:
        break
    size -= 2

bb = d.textbbox((0, 0), text, font=font)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
tx = (W - tw) // 2
ty = y0 + (y1 - y0 - th) // 2 - 2
d.text((tx, ty), text, font=font, fill=(255, 255, 255, 255))

rgb = im.convert("RGB")
assets = Path(r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets")
rgb.save(assets / "flyer-front-flat.png")
rgb.save(assets / "flyer-front.png")
out300 = rgb.resize((1275, 3300), Image.Resampling.LANCZOS)
out300.save(assets / "flyer-front-300dpi.png", "PNG", dpi=(300, 300))
print("saved $20 FIRST CLEAN")

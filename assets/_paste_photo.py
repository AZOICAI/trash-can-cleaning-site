"""Paste the real before/after photo into the door hanger photo slot."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import statistics

hanger_path = Path(
    r"C:\Users\jaron\.cursor\projects\c-Users-jaron-Projects-trash-can-cleaning-site\assets\door-hanger-front-photo-focus.png"
)
photo_path = Path(r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets\before-after-real.png")
out = Path(r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets\door-hanger-front-photo-focus.png")

hanger = Image.open(hanger_path).convert("RGBA")
photo = Image.open(photo_path).convert("RGB")
W, H = hanger.size
px = hanger.load()

def is_solid_dark_green(y):
    samples = [px[x, y][:3] for x in range(8, W - 8, 3)]
    avg = [sum(c[i] for c in samples) / len(samples) for i in range(3)]
    if not (20 <= avg[1] <= 95 and avg[0] < 80):
        return False
    for i in range(3):
        if statistics.pvariance(c[i] for c in samples) > 28 * 28:
            return False
    return True

# Find SEE BACK bar then photo region under it, until 15% promo bar
see_top = next((y for y in range(int(H * 0.28), int(H * 0.45)) if is_solid_dark_green(y)), int(H * 0.34))
y = see_top
while y < H and is_solid_dark_green(y):
    y += 1
photo_top = y + 2

promo_top = next(
    (y for y in range(int(H * 0.52), int(H * 0.85)) if is_solid_dark_green(y) and y > photo_top + 40),
    int(H * 0.68),
)
photo_bot = promo_top - 4

# Side margins - keep a little inset
x0, x1 = int(W * 0.06), int(W * 0.94)
slot_w, slot_h = x1 - x0, photo_bot - photo_top

# Fit photo into slot (cover, center-crop)
scale = max(slot_w / photo.width, slot_h / photo.height)
nw, nh = int(photo.width * scale), int(photo.height * scale)
photo = photo.resize((nw, nh), Image.Resampling.LANCZOS)
left = (nw - slot_w) // 2
top = (nh - slot_h) // 2
photo = photo.crop((left, top, left + slot_w, top + slot_h))

hanger.paste(photo, (x0, photo_top))

# BEFORE / AFTER labels
draw = ImageDraw.Draw(hanger)
try:
    f = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", size=max(14, int(H * 0.018)))
except OSError:
    f = ImageFont.load_default()

half = slot_w // 2
for label, tx in (("BEFORE", x0 + 10), ("AFTER", x0 + half + 10)):
    bb = draw.textbbox((0, 0), label, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = 6
    ty = photo_bot - th - 16
    draw.rounded_rectangle(
        [tx - pad, ty - pad, tx + tw + pad, ty + th + pad],
        radius=5,
        fill=(20, 20, 20, 220) if label == "BEFORE" else (29, 75, 44, 230),
    )
    draw.text((tx, ty), label, font=f, fill=(255, 255, 255, 255))

rgb = hanger.convert("RGB")
rgb.save(out, "PNG")
rgb.save(hanger_path, "PNG")
print("pasted photo", slot_w, slot_h, "at", photo_top, promo_top)

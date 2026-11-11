"""Build 300 DPI Trash Doctor front flyer with exact before/after photo."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

DPI = 300
# Standard door-hanger print size
WIDTH_IN, HEIGHT_IN = 4.25, 11.0
W, H = int(WIDTH_IN * DPI), int(HEIGHT_IN * DPI)  # 1275 x 3300

GREEN_DARK = (29, 75, 44)
GREEN_MID = (74, 110, 58)
GREEN_ACCENT = (108, 179, 63)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)

assets = Path(r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets")
logo = Image.open(assets / "logo.png").convert("RGBA")
photo = Image.open(assets / "before-after-real.png").convert("RGB")

img = Image.new("RGB", (W, H), WHITE)
draw = ImageDraw.Draw(img)


def font(size, bold=True):
    path = (
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"
    )
    return ImageFont.truetype(path, size=size)


def center_text(text, y, fnt, fill=BLACK):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw = bb[2] - bb[0]
    draw.text(((W - tw) // 2, y), text, font=fnt, fill=fill)
    return bb[3] - bb[1]


# --- Header ---
header_h = int(H * 0.13)
draw.rectangle([0, 0, W, header_h], fill=GREEN_DARK)
center_text("MYTRASHDOCTOR.COM", int(DPI * 0.18), font(int(DPI * 0.14)), WHITE)

# Door hole
hole_r = int(DPI * 0.42)
hole_cx, hole_cy = W // 2, int(header_h * 0.62)
draw.ellipse(
    [hole_cx - hole_r, hole_cy - hole_r, hole_cx + hole_r, hole_cy + hole_r],
    fill=WHITE,
)

# White peaked transition into content
peak_y = header_h
draw.polygon(
    [(0, peak_y), (W // 2, peak_y + int(DPI * 0.25)), (W, peak_y)],
    fill=GREEN_DARK,
)

# --- Logo (bigger) ---
logo_w = int(W * 0.88)
logo_h = int(logo.height * (logo_w / logo.width))
logo_r = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
logo_y = header_h + int(DPI * 0.15)
img.paste(logo_r, ((W - logo_w) // 2, logo_y), logo_r)

# Slogan
y = logo_y + logo_h + int(DPI * 0.12)
center_text("— THE CURE FOR STINKY BINS. —", y, font(int(DPI * 0.11)), GREEN_DARK)

# Headline — 2 lines, no periods
y += int(DPI * 0.28)
f_head = font(int(DPI * 0.28))
for line in ("Your Trash Cans", "Professionally Cleaned"):
    h = center_text(line, y, f_head, BLACK)
    y += h + int(DPI * 0.06)

# SEE BACK button (above photo)
y += int(DPI * 0.12)
btn_w, btn_h = int(W * 0.82), int(DPI * 0.38)
btn_x = (W - btn_w) // 2
draw.rounded_rectangle(
    [btn_x, y, btn_x + btn_w, y + btn_h],
    radius=btn_h // 2,
    fill=GREEN_DARK,
)
f_btn = font(int(DPI * 0.12))
label = "SEE BACK FOR MORE DETAILS"
bb = draw.textbbox((0, 0), label, font=f_btn)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
draw.text(
    (btn_x + (btn_w - tw) // 2, y + (btn_h - th) // 2 - 2),
    label,
    font=f_btn,
    fill=WHITE,
)
y += btn_h + int(DPI * 0.18)

# --- Before/After photo (bigger, EXACT user image) ---
# Leave room for 15% OFF + footer
footer_block = int(H * 0.22)
max_photo_bottom = H - footer_block
max_photo_h = max_photo_bottom - y - int(DPI * 0.08)
photo_w = int(W * 0.92)
photo_h = int(photo.height * (photo_w / photo.width))
if photo_h > max_photo_h:
    # width-limited by height room — still keep as large as possible
    photo_h = max_photo_h
    photo_w = int(photo.width * (photo_h / photo.height))
    # If that makes it too narrow, expand height priority differently
    # Prefer filling width: crop top/bottom of photo if needed
    photo_w = int(W * 0.92)
    scale = photo_w / photo.width
    scaled_h = int(photo.height * scale)
    photo_scaled = photo.resize((photo_w, scaled_h), Image.Resampling.LANCZOS)
    if scaled_h > max_photo_h:
        top = (scaled_h - max_photo_h) // 2
        photo_scaled = photo_scaled.crop((0, top, photo_w, top + max_photo_h))
        photo_h = max_photo_h
    else:
        photo_h = scaled_h
else:
    photo_scaled = photo.resize((photo_w, photo_h), Image.Resampling.LANCZOS)

photo_x = (W - photo_w) // 2
frame = int(DPI * 0.04)
draw.rectangle(
    [
        photo_x - frame,
        y - frame,
        photo_x + photo_w + frame,
        y + photo_h + frame,
    ],
    fill=WHITE,
    outline=GREEN_DARK,
    width=max(2, int(DPI * 0.01)),
)
img.paste(photo_scaled, (photo_x, y))

# BEFORE / AFTER tags
f_tag = font(int(DPI * 0.10))
half = photo_w // 2
for text, tx_base, bg in (
    ("BEFORE", photo_x + int(DPI * 0.08), (20, 20, 20)),
    ("AFTER", photo_x + half + int(DPI * 0.08), GREEN_DARK),
):
    bb = draw.textbbox((0, 0), text, font=f_tag)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = int(DPI * 0.04)
    ty = y + photo_h - th - int(DPI * 0.1)
    draw.rounded_rectangle(
        [tx_base - pad, ty - pad, tx_base + tw + pad, ty + th + pad],
        radius=int(DPI * 0.03),
        fill=bg,
    )
    draw.text((tx_base, ty), text, font=f_tag, fill=WHITE)

photo_bottom = y + photo_h + frame

# --- 15% OFF (moderately thin) ---
promo_top = photo_bottom + int(DPI * 0.1)
promo_h = int(DPI * 0.85)
draw.rectangle([0, promo_top, W, promo_top + promo_h], fill=GREEN_DARK)
f_off = font(int(DPI * 0.36))
f_with = font(int(DPI * 0.14), bold=False)
t1, t2 = "15% OFF", "with this flyer"
bb1 = draw.textbbox((0, 0), t1, font=f_off)
bb2 = draw.textbbox((0, 0), t2, font=f_with)
block = (bb1[3] - bb1[1]) + int(DPI * 0.05) + (bb2[3] - bb2[1])
ty = promo_top + (promo_h - block) // 2
draw.text(((W - (bb1[2] - bb1[0])) // 2, ty), t1, font=f_off, fill=WHITE)
draw.text(
    ((W - (bb2[2] - bb2[0])) // 2, ty + (bb1[3] - bb1[1]) + int(DPI * 0.05)),
    t2,
    font=f_with,
    fill=WHITE,
)

# --- Phone footer ---
footer_top = promo_top + promo_h
draw.rectangle([0, footer_top, W, H], fill=GREEN_MID)
center_text(
    "(469) 742-1073",
    footer_top + int((H - footer_top - DPI * 0.28) / 2),
    font(int(DPI * 0.28)),
    WHITE,
)

out = assets / "flyer-front-300dpi.png"
img.save(out, "PNG", dpi=(DPI, DPI))
# Also update main flyer-front for convenience
img_web = img.resize((1024, int(1024 * H / W)), Image.Resampling.LANCZOS)
img_web.save(assets / "flyer-front.png", "PNG", dpi=(DPI, DPI))
img_web.save(assets / "door-hanger-front-photo-focus.png", "PNG", dpi=(DPI, DPI))

print("saved", out, "size_px", img.size, "inches", WIDTH_IN, HEIGHT_IN, "dpi", DPI)
print("photo_used", assets / "before-after-real.png", photo.size)

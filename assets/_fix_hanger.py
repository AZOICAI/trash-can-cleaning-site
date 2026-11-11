from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

src = Path(
    r"C:\Users\jaron\.cursor\projects\c-Users-jaron-Projects-trash-can-cleaning-site\assets\door-hanger-front-base-clean.png"
)
out = Path(
    r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets\door-hanger-front-photo-focus.png"
)
out_cursor = Path(
    r"C:\Users\jaron\.cursor\projects\c-Users-jaron-Projects-trash-can-cleaning-site\assets\door-hanger-front-photo-focus.png"
)

img = Image.open(src).convert("RGBA")
w, h = img.size

# One button overlaid on upper-middle of before/after photos
btn_w, btn_h = int(w * 0.70), int(h * 0.05)
btn_x = (w - btn_w) // 2
btn_y = int(h * 0.48)
r = btn_h // 2
green = (29, 75, 44, 255)

ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
od.rounded_rectangle(
    [btn_x + 2, btn_y + 3, btn_x + btn_w + 2, btn_y + btn_h + 3],
    radius=r,
    fill=(0, 0, 0, 80),
)
od.rounded_rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], radius=r, fill=green)

font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", size=max(18, int(h * 0.021)))
text = "SEE BACK FOR MORE DETAILS"
bb = od.textbbox((0, 0), text, font=font)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
od.text(
    (btn_x + (btn_w - tw) // 2, btn_y + (btn_h - th) // 2 - 1),
    text,
    font=font,
    fill=(255, 255, 255, 255),
)

final = Image.alpha_composite(img, ov).convert("RGB")
final.save(out, "PNG")
final.save(out_cursor, "PNG")
# also keep clean base in project
Path(
    r"C:\Users\jaron\Projects\trash-can-cleaning-site\assets\door-hanger-front-base-clean.png"
).write_bytes(src.read_bytes())
print("saved", out)

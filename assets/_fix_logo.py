"""Make logo.png background transparent and trim padding."""
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    raise SystemExit("Install Pillow: pip install pillow")

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "logo.png"
OUT = ROOT / "logo.png"


def main() -> None:
    if not SRC.exists():
        raise SystemExit(f"Missing {SRC}")

    im = Image.open(SRC).convert("RGBA")
    pixels = im.load()
    w, h = im.size

    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            # Remove light grey/white gradient background.
            if r > 210 and g > 210 and b > 210:
                pixels[x, y] = (r, g, b, 0)
            elif r > 180 and g > 180 and b > 180 and abs(r - g) < 20 and abs(g - b) < 20:
                pixels[x, y] = (r, g, b, 0)

    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)

    im.save(OUT, "PNG")
    print(f"Saved transparent logo: {OUT} ({im.size[0]}x{im.size[1]})")


if __name__ == "__main__":
    main()

"""Generate wide counsel-banner visual for left column."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ASSETS / "counsel-banner-visual.jpg"

W, H = 960, 300
CREAM = (247, 243, 238)


def cover_crop(img: Image.Image, tw: int, th: int) -> Image.Image:
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return img.crop((left, top, left + tw, top + th))


def main() -> None:
    candle = Image.open(ASSETS / "hero-focus-candle.jpg").convert("RGB")
    altar = Image.open(ASSETS / "intro-altar.jpg").convert("RGB")

    canvas = Image.new("RGB", (W, H), CREAM)

    # Background: soft blurred altar across full width
    bg = cover_crop(altar, W, H)
    bg = bg.filter(ImageFilter.GaussianBlur(radius=6))
    enhancer = ImageEnhance.Brightness(bg)
    bg = enhancer.enhance(0.55)
    canvas.paste(bg, (0, 0))

    # Foreground candle — full panel height
    fg = cover_crop(candle, W, H)
    fg = ImageEnhance.Contrast(fg).enhance(1.08)
    canvas.paste(fg, (0, 0))

    # Feather blend candle into cream (horizontal)
    grad = Image.new("L", (W, H), 0)
    draw = ImageDraw.Draw(grad)
    for x in range(W):
        if x < int(W * 0.35):
            alpha = 0
        elif x < int(W * 0.88):
            t = (x - int(W * 0.35)) / (W * 0.53)
            alpha = int(255 * min(1.0, t**1.15))
        else:
            alpha = 255
        draw.line([(x, 0), (x, H)], fill=alpha)

    cream_layer = Image.new("RGB", (W, H), CREAM)
    canvas = Image.composite(cream_layer, canvas, grad)

    # Warm glow near candle
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse((-40, H // 2 - 140, 280, H // 2 + 140), fill=(255, 170, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=45))
    canvas = Image.blend(canvas, glow, alpha=0.12)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT, "JPEG", quality=92, optimize=True, progressive=True)
    print(f"Wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""Render Swiss Sales favicon and social card using the original SVG ibex mark."""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
import cairosvg

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

NAVY = "#17263C"
CHAMPAGNE = "#C6A76F"


def render_svg(path: Path, output_width: int) -> Image.Image:
    payload = cairosvg.svg2png(url=str(path), output_width=output_width)
    return Image.open(BytesIO(payload)).convert("RGBA")


def save_rgb(image: Image.Image, path: Path) -> None:
    image.convert("RGB").save(path, "PNG", optimize=True)


# Favicon: the small, transparent ibex crest on Midnight Navy (no cream sticker).
icon = render_svg(ASSETS / "crest-mark.svg", 304)
favicon = Image.new("RGBA", (512, 512), NAVY)
favicon.alpha_composite(icon, ((512 - icon.width) // 2, (512 - icon.height) // 2))
save_rgb(favicon, ASSETS / "favicon-512.png")

# Social sharing image: original ibex crest + wordmark, now ivory and champagne.
# Render into an uncluttered navy canvas with restrained gold rules.
logo = render_svg(ASSETS / "logo-lockup-dark.svg", 900)
social = Image.new("RGBA", (1200, 630), NAVY)
draw = ImageDraw.Draw(social)
draw.line((72, 53, 1128, 53), fill=CHAMPAGNE, width=2)
draw.line((72, 576, 1128, 576), fill=CHAMPAGNE, width=2)
social.alpha_composite(logo, ((1200 - logo.width) // 2, (630 - logo.height) // 2))
save_rgb(social, ASSETS / "social-preview.png")
print("Generated Swiss Sales Midnight Navy and Champagne favicon and social preview.")

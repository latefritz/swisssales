#!/usr/bin/env python3
"""Export the outlined graphite/platinum SVG masters for browsers and sharing."""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
import cairosvg

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

GRAPHITE = "#24272B"
PLATINUM = "#D8DADC"


def render_svg(path: Path, output_width: int) -> Image.Image:
    payload = cairosvg.svg2png(url=str(path), output_width=output_width)
    return Image.open(BytesIO(payload)).convert("RGBA")


def save_rgb(image: Image.Image, path: Path) -> None:
    image.convert("RGB").save(path, "PNG", optimize=True)


# The favicon master has optical line weights for small sizes, no tiny lettering,
# and safe margins on its graphite canvas. Downsample from a clean 4x render.
icon = render_svg(ASSETS / "favicon.svg", 2048)
for filename, size in (
    ("favicon-512.png", 512),
    ("favicon-32.png", 32),
    ("apple-touch-icon.png", 180),
):
    raster = icon.resize((size, size), Image.Resampling.LANCZOS)
    save_rgb(raster, ASSETS / filename)

# Keep the full outlined crest and wordmark together without clipping or
# stretching. Text is geometry, so the export never depends on system fonts.
logo = render_svg(ASSETS / "logo-lockup-dark.svg", 1200)
logo.thumbnail((1000, 480), Image.Resampling.LANCZOS)
social = Image.new("RGBA", (1200, 630), GRAPHITE)
draw = ImageDraw.Draw(social)
draw.line((72, 53, 1128, 53), fill=PLATINUM, width=2)
draw.line((72, 576, 1128, 576), fill=PLATINUM, width=2)
social.alpha_composite(logo, ((1200 - logo.width) // 2, (630 - logo.height) // 2))
save_rgb(social, ASSETS / "social-preview.png")
print("Generated Swiss Sales graphite and platinum icons and social preview.")

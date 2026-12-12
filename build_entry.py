#!/usr/bin/env python3
"""Build entry.png for "One Image: The Fridge at 3 A.M."

The source scene is already square (1024x1024): a chocolate cake with a
slice missing, sweating and holding the knife, while the eggs and the
tomatoes point at it in accusation. No crop is needed or wanted -- the
whole joke, cake on the right and accusers on the left, must survive.
This script only re-encodes it as a palette PNG under the 1 MiB gate,
deterministically: same input, same output bytes.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source.jpg"
OUTPUT = HERE / "entry.png"

TARGET = 1024
MAX_BYTES = 1024 * 1024


def build() -> Path:
    with Image.open(SOURCE) as opened:
        image = opened.convert("RGBA")

    if image.size != (TARGET, TARGET):
        # Resize only, never crop: cropping would amputate either the
        # cake or its accusers and kill the two-second joke.
        image = image.resize((TARGET, TARGET), Image.LANCZOS)

    # A truecolor 1024x1024 PNG of a painted scene risks the 1 MiB cap;
    # an adaptive 256-colour palette keeps the fridge glow, the glossy
    # chocolate and the red tomatoes clean at a fraction of the cap.
    try:
        palette = image.quantize(colors=256, method=Image.Quantize.LIBIMAGEQUANT)
    except Exception:
        palette = image.convert("RGB").quantize(
            colors=256, method=Image.Quantize.MEDIANCUT
        )
    palette.save(OUTPUT, format="PNG", optimize=True, compress_level=9)

    size = OUTPUT.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")

    print(f"entry.png: {TARGET}x{TARGET}, {size} bytes")
    return OUTPUT


if __name__ == "__main__":
    build()

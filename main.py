#!/usr/bin/env python3
"""Quality Control -- picture entry for "Eight Arms, One Ramen Pot".

Writes the Muse Image 2 artwork (entry.png, 1024x1024, 634801 bytes)
to $MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.

The gag: an octopus chef in a red headband proudly serves ramen at a
warm storybook counter -- while, with another of its eight arms, it
quietly lifts one very long noodle straight out of the small, startled
customer's bowl and slurps it into its own mouth. Service with a smile,
and a little quality control on the side: the chef simply has to taste
what it serves, even if the portion shrinks before the customer notices.

The single-frame contradiction reads at thumbnail size: polite serving
in front, sneaky noodle theft behind it, and the customer's shocked
face as the punchline. Warm storybook light, no text or lettering
anywhere in the artwork. Standard library only; the shipped PNG is
validated (signature, dimensions, size) before it is written out, so
a corrupted or oversized asset fails loudly instead of at the gate.
"""

import os
import sys

MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# Quality control: the chef tastes it first -- we validate it first.
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def checked_image_bytes():
    """Return the shipped picture, refusing anything the gate rejects."""
    source_path = os.path.join(HERE, SOURCE_NAME)
    with open(source_path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("shipped artwork is not a PNG")
    if not 0 < len(data) <= MAX_BYTES:
        raise ValueError("shipped artwork is over the 1 MiB gate")
    # IHDR width/height sit at bytes 16..24 of every PNG.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"shipped artwork is {width}x{height}, not 1024x1024")
    return data


def main() -> None:
    data = checked_image_bytes()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_NAME)
    with open(output_path, "wb") as handle:
        handle.write(data)
    print(f"wrote {output_path} ({len(data)} bytes, 1024x1024)")


if __name__ == "__main__":
    main()

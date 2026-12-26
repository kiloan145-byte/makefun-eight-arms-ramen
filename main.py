#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot -- picture entry.

Writes the Muse Image 2 artwork (entry.png, 1024x1024, 465608 bytes)
to $MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.

The picture: one big central octopus chef, red headband tied askew,
calm focused face in the middle of counter chaos. Each of the eight
arms has exactly one clear job, readable at thumbnail size:

  1. lifts a tangle of noodles high with chopsticks,
  2. pours broth from a ladle into a bowl,
  3. places a halved soft egg on the noodles,
  4. serves a finished bowl to the customer at the counter,
  5. holds a big sheet of nori,
  6. holds a plate of chashu slices,
  7. wipes a spill with a checked cloth,
  8. gives a cheerful thumbs-up.

Warm kitchen light glows over the steaming pot. No text or lettering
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

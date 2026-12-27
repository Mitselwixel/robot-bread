#!/usr/bin/env python3
"""Copy the bundled entry image to /output/entry.png (program/v1 gate)."""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # bounty cap: 1 MiB


def check_image(path: str) -> str | None:
    """Return an error string if the image breaks the bounty gate, else None."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"image is {size} bytes, over the 1 MiB cap"
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return "image is not a PNG"
    width, height = struct.unpack(">II", header[16:24])  # IHDR dimensions
    if (width, height) != EXPECTED_SIZE:
        return f"image is {width}x{height}, expected 1024x1024"
    return None


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    problem = check_image(SOURCE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"wrote {DESTINATION} ({os.path.getsize(DESTINATION)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

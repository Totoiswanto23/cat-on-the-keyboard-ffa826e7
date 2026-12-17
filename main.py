#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — make.fun picture entry.

Copies the bundled cat.png (1024x1024 PNG, under 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Pure stdlib; validates the PNG signature, IHDR dimensions and size.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED = (1024, 1024)


def png_dimensions(data):
    """Return (width, height) from a PNG IHDR chunk, or raise ValueError."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"cat.png is {len(data)} bytes, over the 1 MiB gate")
    dims = png_dimensions(data)
    if dims != EXPECTED:
        raise SystemExit(f"cat.png is {dims[0]}x{dims[1]}, expected 1024x1024")

    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({len(data)} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

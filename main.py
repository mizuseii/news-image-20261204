#!/usr/bin/env python3
"""news-image-20261204: write the 4 December 2026 world-news infographic.

The entry image is vendored as entry.png (drawn at build time by
draw_news.py from 40 sourced stories of Friday 4 December 2026, with an
AI-generated globe illustration in the masthead). This program copies it
byte-for-byte to the output directory, so both runs write identical bytes.

No network, standard library only. Output defaults to /output/entry.png;
MAKEFUN_OUTPUT_DIR overrides it (used by the kit's local run).
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

# sha256 of entry.png as vendored in this commit.
EXPECTED_SHA256 = "7dff34cdc98db7afefc764e1d432ccb0c70db1f37981917f77fc373227c59085"
EXPECTED_SIZE = 164001  # bytes; filled in below by the build step


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")

    with open(SRC, "rb") as fh:
        data = fh.read()

    # PNG magic.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG file")
    # IHDR: width and height must be 1024x1024.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail(f"entry.png is {width}x{height}, expected 1024x1024")
    # Size cap: at most 1 MiB.
    if len(data) > 1048576:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    # Integrity: the vendored bytes must match the committed hash.
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail(f"entry.png sha256 mismatch: {digest}")
    if EXPECTED_SIZE and len(data) != EXPECTED_SIZE:
        fail(f"entry.png size mismatch: {len(data)} != {EXPECTED_SIZE}")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, out_path)

    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        fail("output bytes differ from entry.png")
    print(f"wrote {out_path} ({len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()[:16]}...)")


if __name__ == "__main__":
    main()

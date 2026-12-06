#!/usr/bin/env python3
"""Write the shipped front-page image to the output directory.

The entry image was painted once, in the build session, and ships in this
repository as entry.png. This program only moves those bytes to
$MAKEFUN_OUTPUT_DIR/entry.png, so every run writes identical bytes.
Standard library only; no network, no randomness, no arguments.
"""
import hashlib
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 1048576
WIDTH = 1024
HEIGHT = 1024


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > LIMIT:
        raise SystemExit("entry.png is over the 1 MiB cap")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise SystemExit(
            f"entry.png must be {WIDTH}x{HEIGHT}, got {width}x{height}"
        )
    with open(dst, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    with open(dst, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != digest:
            raise SystemExit("entry.png copy failed integrity check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

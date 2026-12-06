#!/usr/bin/env python3
"""Write the shipped front-page image to the output directory.

The entry image was painted once, in the build session, and ships in this
repository as entry.png. This program only moves those bytes to
$MAKEFUN_OUTPUT_DIR/entry.png, so every run writes identical bytes.
Standard library only; no network, no randomness, no arguments.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 1048576


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out, "entry.png")
    with open(src, "rb") as f:
        head = f.read(8)
        f.seek(0, os.SEEK_END)
        size = f.tell()
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if size > LIMIT:
        raise SystemExit("entry.png is over the 1 MiB cap")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

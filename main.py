#!/usr/bin/env python3
"""Ship the pre-rendered v1.3 entry image to $MAKEFUN_OUTPUT_DIR.

The picture itself is drawn at build time by draw.py, which lives
outside this repository. This script does nothing creative: it checks
that entry.png is a real 1024x1024 PNG under the 1 MiB limit, copies
the bytes to the output directory, and proves the copy is byte-identical
with a streaming SHA-256 comparison. Standard library only — no PIL,
no re-rendering, no network access.
"""
import hashlib
import os
import shutil
import struct
import sys

LIMIT = 1048576  # 1 MiB
EXPECTED_W, EXPECTED_H = 1024, 1024
READ_SIZE = 1 << 16


def die(message):
    print("error: " + message, file=sys.stderr)
    return 1


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(READ_SIZE)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, or None."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(root, "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not dest_dir:
        return die("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(src):
        return die("entry.png is missing from " + root)
    if os.path.getsize(src) > LIMIT:
        return die("entry.png is over the 1 MiB limit")
    size = dimensions(src)
    if size is None:
        return die("entry.png is not a PNG file")
    if size != (EXPECTED_W, EXPECTED_H):
        return die("entry.png is %dx%d, expected 1024x1024" % size)
    os.makedirs(dest_dir, exist_ok=True)
    dst = os.path.join(dest_dir, "entry.png")
    before = digest(src)
    shutil.copyfile(src, dst)
    after = digest(dst)
    if after != before:
        return die("copied file failed byte verification")
    print("entry.png (%d bytes, sha256 %s) -> %s"
          % (os.path.getsize(dst), after, dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())

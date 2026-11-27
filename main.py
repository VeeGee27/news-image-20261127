#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR.

Stdlib only. The image is rendered at build time by draw.py; this
entrypoint never imports PIL and never re-renders anything: it copies
the bytes and verifies them with a streaming SHA-256 hash. It also
rejects a missing file, a non-PNG file, and a file over the 1 MiB
competition limit before copying anything.
"""
import hashlib
import os
import shutil
import sys

CHUNK = 65536
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB, the competition's image size limit


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(src):
        print("error: %s is missing" % src, file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("error: %s is %d bytes, over the 1 MiB limit" % (src, size),
              file=sys.stderr)
        return 1
    with open(src, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("error: %s is not a PNG file" % src, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    expected = sha256_file(src)
    shutil.copyfile(src, dst)
    actual = sha256_file(dst)
    if actual != expected:
        print("error: byte verification failed after copy", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

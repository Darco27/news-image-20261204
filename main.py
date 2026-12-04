#!/usr/bin/env python3
"""News-image entry for make.fun competition news-image-20261204.

Copies the entry image (entry.png beside this file) to the grader's
output directory as entry.png. Standard library only; no network, no
randomness: every run writes the same bytes.

Before copying, the source image is validated: it must exist, be
non-empty, be at most 1 MiB, and start with PNG or JPEG magic bytes.
The copy is written atomically (temp file in the output directory,
then os.replace) so a failed run never leaves a partial entry.png.
"""

import os

MAX_BYTES = 1 * 1024 * 1024
MAGIC = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")  # PNG, JPEG


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")

    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if not data:
        raise SystemExit("entry.png is empty")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(MAGIC):
        raise SystemExit("entry.png is not a PNG or JPEG (bad magic bytes)")

    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dst)


if __name__ == "__main__":
    main()

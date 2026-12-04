#!/usr/bin/env python3
"""News-image entry for make.fun competition news-image-20261204.

Copies the entry image (entry.png, a JPEG by its first bytes) beside this
file to the grader's output directory as entry.png. Standard library only;
no network, no randomness: every run writes the same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(
    os.path.join(HERE, "entry.png"),
    os.path.join(OUT_DIR, "entry.png"),
)

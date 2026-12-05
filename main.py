#!/usr/bin/env python3
"""main.py — news-image-20261205 entrypoint (standard library only).

Copies the pre-rendered front page (entry.png, committed in this repo)
byte-for-byte to /output/entry.png. No network, no third-party imports.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

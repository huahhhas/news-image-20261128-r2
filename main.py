#!/usr/bin/env python3
"""news-image-20261128 R2 entry.

Sums up the world news of Saturday 28 November 2026 in one image.
Writes the bundled front-page image to /output/entry.png.

Standard library only, no network. Deterministic: the output is a
byte-for-byte copy of the entry.png shipped in this repo.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    src = os.path.join(HERE, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

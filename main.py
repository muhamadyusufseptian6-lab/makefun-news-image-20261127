#!/usr/bin/env python3
"""news-image-20261127 entry program.

Copies the entry image (entry.png, held in this repository next to this
script) to $MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no
network, fully deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys


def main() -> int:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(repo_dir, "entry.png")
    if not os.path.isfile(src):
        print(f"error: entry image not found: {src}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())

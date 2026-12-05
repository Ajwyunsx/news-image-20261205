#!/usr/bin/env python3
"""Copy the finished poster into /output/entry.png.

Stdlib only, deterministic: same input bytes produce the same output bytes.
"""

import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1

    os.makedirs(OUT_DIR, exist_ok=True)

    # copyfile is byte-for-byte; no timestamps, no recompression.
    shutil.copyfile(SRC, OUT)

    size = os.path.getsize(OUT)
    sys.stdout.write("wrote %s (%d bytes)\n" % (OUT, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

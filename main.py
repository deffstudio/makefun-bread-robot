#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png: a tiny, earnest kitchen
robot dusted in flour, proudly holding up a hilariously lopsided loaf of
sourdough bread. Reads its image payload from entry_image.py and writes
with a size guard against the 1 MiB gate.
"""

import base64
import os
import sys

from entry_image import PAYLOAD

MAX_BYTES = 1_048_576


def write_entry(out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    data = base64.b64decode("".join(PAYLOAD))
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    return path


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    path = write_entry(out_dir)
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes, {size / 1024:.1f} KiB)")
    if size > MAX_BYTES:
        print("gate failed: file exceeds 1 MiB")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

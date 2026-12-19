#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Copies the entry picture (a tiny, earnest kitchen robot dusted in flour,
proudly holding up a hilariously lopsided loaf of sourdough bread) from
the repository to /output/entry.png, guarding the 1 MiB gate.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576


def write_entry(out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(src)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, path)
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

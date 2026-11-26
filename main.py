#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261125, variant D.

Copies the committed entry.png to the output directory, byte for byte.
Pure standard library only, so it runs in the grader sandbox, which
installs nothing: no Pillow, no fonts, no network. The image itself was
rendered locally during the build and committed alongside this file.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard against a truncated or non-PNG copy: entry.png must start
    # with the PNG magic bytes, and the copy must be byte-identical.
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if actual != expected or not actual.startswith(b"\x89PNG\r\n\x1a\n"):
        print("error: output entry.png is not a byte-identical PNG copy",
              file=sys.stderr)
        return 1
    print(f"wrote {dst} ({len(actual)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

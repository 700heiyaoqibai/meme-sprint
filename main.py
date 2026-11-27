# The entrypoint for make.fun's "Meme Sprint 3: AI Agent Goes Rogue".
# Written by hand in this session. The meme itself (entry.png, in this
# repository) was drawn by art/make_image.py, also written by hand here;
# this program's whole job is to write that image to the output folder
# exactly as committed: /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB, at most 1024x1024


def main():
    data = open(SOURCE, "rb").read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    # IHDR sits right after the 8-byte signature: width and height, big-endian.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit(f"entry.png is {width}x{height}, over the 1024x1024 gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)
    os.chmod(target, 0o644)

    # Read it back: the copy in /output must be byte-identical.
    if open(target, "rb").read() != data:
        sys.exit("the written entry.png differs from the committed one")
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()

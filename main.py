#!/usr/bin/env python3
"""news-image-20261205 V4 entrypoint.

Copies the bundled image to the output directory. Standard library only,
no network, fully deterministic: the bytes written are exactly the bytes
of entry.png in this repository. Before writing, the bundled file is
checked against the competition gate: a whole PNG, at most 1 MiB and at
most 1024 by 1024 pixels.
"""

import hashlib
import os
import struct
import sys

ENTRY = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(data):
    """Return (width, height) if data is a whole PNG within the limits."""
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY)
    with open(src, "rb") as fin:
        data = fin.read()
    width, height = check_png(data)
    with open(dst, "wb") as fout:
        fout.write(data)
    os.chmod(dst, 0o644)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, %dx%d PNG, sha256 %s)"
          % (dst, len(data), width, height, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())

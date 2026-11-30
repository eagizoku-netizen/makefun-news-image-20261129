#!/usr/bin/env python3
"""Validate news.png and copy it to $MAKEFUN_OUTPUT_DIR/entry.png.

Standard library only. The image path is resolved relative to this file,
so the program works from any working directory.
"""

import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news.png")
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    if not os.path.isfile(SRC):
        fail(f"news.png not found at {SRC}")
    with open(SRC, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        fail(f"news.png is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != PNG_SIGNATURE:
        fail("news.png does not start with the PNG signature")

    # Walk every chunk, checking its CRC, and read the IHDR dimensions.
    pos = 8
    width = height = None
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated PNG chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail(f"truncated PNG chunk {ctype!r}")
        chunk = data[pos + 4:end - 4]
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = zlib.crc32(chunk) & 0xFFFFFFFF
        if crc_actual != crc_stored:
            fail(f"bad CRC in PNG chunk {ctype!r}")
        if ctype == b"IHDR":
            if length != 13:
                fail("IHDR chunk has wrong length")
            # chunk holds type + data; the 13 data bytes start at offset 4.
            width, height = struct.unpack(">II", chunk[4:12])
        if ctype == b"IEND":
            seen_iend = True
            break
        pos = end
    if width is None or height is None:
        fail("no IHDR chunk found")
    if (width, height) != (1024, 1024):
        fail(f"news.png is {width}x{height}, expected 1024x1024")
    if not seen_iend:
        fail("no IEND chunk found")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(f"ok: {len(data)} bytes, 1024x1024, copied to {dest}")


if __name__ == "__main__":
    main()

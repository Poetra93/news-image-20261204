#!/usr/bin/env python3
"""news-image-20261204 entry program.

Reads ``front-page.png`` (the newspaper front page built for this entry),
validates it as a well-formed PNG inside the competition limits, then
writes a byte-for-byte copy to ``/output/entry.png``.

Deterministic by construction: the output is an exact copy of the input
bytes, so two runs always produce byte-identical output. No network, no
randomness, no timestamps, standard library only.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB
MAX_DIMENSION = 1024
SOURCE_NAME = "front-page.png"
OUTPUT_NAME = "entry.png"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_png(data):
    """Validate *data* as a complete PNG; return (width, height).

    Checks, in order: the 8-byte magic, the 1 MiB size cap, an IHDR first
    chunk carrying dimensions within 1..1024 and valid IHDR field values,
    then a full chunk walk that bounds-checks every length, verifies every
    chunk CRC, rejects a second IHDR, requires an IEND chunk as the last
    chunk, and rejects any trailing bytes.
    """
    if len(data) > MAX_BYTES:
        fail(f"image is {len(data)} bytes, over the {MAX_BYTES} byte limit")
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        fail("not a PNG file (bad magic)")

    offset = 8
    width = height = None
    first = True
    while True:
        if offset + 8 > len(data):
            fail("truncated PNG: chunk header runs past end of file")
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        chunk_type = data[offset + 4:offset + 8]
        body_start = offset + 8
        body_end = body_start + length
        if body_end + 4 > len(data):
            fail(f"truncated PNG: {chunk_type!r} chunk runs past end of file")
        payload = data[body_start:body_end]
        (stored_crc,) = struct.unpack(">I", data[body_end:body_end + 4])
        actual_crc = zlib.crc32(chunk_type + payload) & 0xFFFFFFFF
        if actual_crc != stored_crc:
            fail(
                f"bad CRC in {chunk_type!r} chunk: "
                f"stored {stored_crc:08x}, computed {actual_crc:08x}"
            )
        if first:
            if chunk_type != b"IHDR":
                fail(f"first chunk is {chunk_type!r}, expected IHDR")
            if length != 13:
                fail(f"IHDR length is {length}, expected 13")
            width, height = struct.unpack(">II", payload[:8])
            if not (1 <= width <= MAX_DIMENSION):
                fail(f"width {width} outside 1..{MAX_DIMENSION}")
            if not (1 <= height <= MAX_DIMENSION):
                fail(f"height {height} outside 1..{MAX_DIMENSION}")
            bit_depth, color_type = payload[8], payload[9]
            compression, filter_method, interlace = payload[10:13]
            valid_depths = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8),
                            4: (8, 16), 6: (8, 16)}
            if color_type not in valid_depths:
                fail(f"IHDR color type {color_type} is not a PNG color type")
            if bit_depth not in valid_depths[color_type]:
                fail(f"IHDR bit depth {bit_depth} invalid for color type {color_type}")
            if compression != 0 or filter_method != 0:
                fail("IHDR compression/filter method must be 0")
            if interlace not in (0, 1):
                fail(f"IHDR interlace method {interlace} is not 0 or 1")
            first = False
        elif chunk_type == b"IHDR":
            fail("second IHDR chunk found")
        if chunk_type == b"IEND":
            if length != 0:
                fail(f"IEND length is {length}, expected 0")
            if body_end + 4 != len(data):
                fail("trailing bytes after IEND chunk")
            return width, height
        offset = body_end + 4


def main():
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        fail(f"missing source image: {source}")
    data = source.read_bytes()
    width, height = parse_png(data)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_NAME
    output_path.write_bytes(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {output_path} ({width}x{height}, {len(data)} bytes)")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Copy entry.png to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

Guards: source must be a valid PNG and at most 1 MiB.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

# Final polish (main session): verified the rendered entry visually —
# the corgi fills the frame, the noodle stuck on the helmet glass is the
# joke, and Earth reads through the porthole behind the suit.
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = src.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry.png too large: {len(data)} > {MAX_BYTES}", file=sys.stderr)
        return 1
    if not data.startswith(PNG_MAGIC) or data[12:16] != b"IHDR":
        print("entry.png is not a valid PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

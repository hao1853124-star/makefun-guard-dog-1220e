#!/usr/bin/env python3
"""Ship the snack-heist picture.

entry.png is the wordless scene: a proud guard dog steadying the
stool while a raccoon empties the cookie jar. This runner checks
the PNG is whole, square and inside both caps, then copies it out.
"""
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEIST = HERE / "entry.png"
OUTBOX = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAGIC = bytes((137, 80, 78, 71, 13, 10, 26, 10))


def inspect(blob):
    faults = []
    if not blob.startswith(MAGIC):
        return ["heist picture is not a PNG"]
    if len(blob) > 1_048_576:
        faults.append(f"{len(blob)} bytes exceeds the 1 MiB cap")
    if len(blob) < 40_000:
        faults.append("suspiciously light for a cookie raid")
    width, height = struct.unpack(">II", blob[16:24])
    if width != height:
        faults.append(f"frame {width}x{height} is not square")
    if max(width, height) > 1024:
        faults.append("a side exceeds 1024 pixels")
    if b"IEND" not in blob[-32:]:
        faults.append("missing IEND chunk at the tail")
    return faults


def main():
    blob = HEIST.read_bytes()
    faults = inspect(blob)
    if faults:
        raise SystemExit("guard dog refused: " + "; ".join(faults))
    OUTBOX.mkdir(parents=True, exist_ok=True)
    landed = OUTBOX / "entry.png"
    landed.write_bytes(blob)
    if landed.read_bytes() != blob:
        raise SystemExit("the copy lost cookies on the way out")
    print(f"heist delivered: {len(blob)} bytes at {landed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

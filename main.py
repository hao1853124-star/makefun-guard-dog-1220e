#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist entry runner.

Loads entry.png next to this file, checks it is a whole square PNG
inside the gate caps (at most 1024x1024 and 1 MiB, ending in IEND),
copies it to the output directory, and re-reads the copy to prove
the round trip is byte-for-byte exact.
"""
import os, struct, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PICTURE=ROOT/"entry.png"
DEST=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
BYTE_LIMIT=1048576
SIDE_LIMIT=1024
SIGNATURE=bytes((137,80,78,71,13,10,26,10))
def check(data):
    faults=[]
    if not data.startswith(SIGNATURE): return ["picture is not a PNG"]
    if len(data)>BYTE_LIMIT: faults.append(f"picture is {len(data)} bytes, limit {BYTE_LIMIT}")
    if len(data)<50000: faults.append("too little image to carry the gag")
    width,height=struct.unpack(">II",data[16:24])
    if max(width,height)>SIDE_LIMIT: faults.append(f"picture is {width}x{height}, side limit {SIDE_LIMIT}")
    if width!=height: faults.append("square frame keeps one focal point")
    if width<512: faults.append("picture too small to read the gag")
    if b"IEND" not in data[-32:]: faults.append("PNG should end with its IEND chunk")
    return faults
def run():
    data=PICTURE.read_bytes(); faults=check(data)
    if faults: raise SystemExit("picture refused: "+"; ".join(faults))
    DEST.mkdir(parents=True,exist_ok=True)
    target=DEST/"entry.png"; target.write_bytes(data)
    if target.read_bytes()!=data: raise SystemExit("copy differs from the picture on disk")
    print(f"OK: {len(data)} bytes -> {target}")
    return 0
if __name__=="__main__": sys.exit(run())

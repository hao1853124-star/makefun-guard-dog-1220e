#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist entry runner.

Loads entry.png next to this file, checks the PNG signature and
size caps, and copies it to the output directory.
"""
import os, struct, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PICTURE=ROOT/"entry.png"
DEST=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
SIGNATURE=bytes((137,80,78,71,13,10,26,10))
def check(data):
    faults=[]
    if not data.startswith(SIGNATURE): return ["picture is not a PNG"]
    if len(data)>1048576: faults.append(f"picture is {len(data)} bytes, over 1 MiB")
    w,h=struct.unpack(">II",data[16:24])
    if max(w,h)>1024: faults.append(f"picture is {w}x{h}, side over 1024")
    return faults
def run():
    data=PICTURE.read_bytes(); faults=check(data)
    if faults: raise SystemExit("picture refused: "+"; ".join(faults))
    DEST.mkdir(parents=True,exist_ok=True)
    (DEST/"entry.png").write_bytes(data)
    print(f"OK: {len(data)} bytes -> {DEST/'entry.png'}")
    return 0
if __name__=="__main__": sys.exit(run())

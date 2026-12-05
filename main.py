#!/usr/bin/env python3
"""Saturday 5 December 2026 — news image entry.

Copies the pre-rendered broadsheet (entry.png, held in this repository)
to the make.fun output directory. No network, no image libraries at
runtime: the program is a plain file copy, so two runs write identical
bytes.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ""))
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size == 0:
        print("copied entry.png is empty", file=sys.stderr)
        return 1
    print(f"Wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

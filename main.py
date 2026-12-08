#!/usr/bin/env python3
"""AI's secret diary one-liner: deliver entry.txt to the output directory."""

import os
import sys
from pathlib import Path


def main() -> int:
    try:
        line = (Path(__file__).resolve().parent / "entry.txt").read_text(
            encoding="utf-8"
        )
    except FileNotFoundError:
        print("entry.txt not found next to main.py", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry.txt is empty, nothing to deliver", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Your Fridge's Worst Advice - v1 entry writer.

Writes the chosen one-liner to /output/entry.txt (or the path given
as argv[1]). The line is a constant: the program is deterministic and
emits byte-identical output on every run.
"""
import sys
from pathlib import Path

LINE = "Cook the chicken at 200 for three minutes — if it's still pink inside, that's just the chicken blushing."

def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

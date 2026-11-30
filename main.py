#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to entry.txt.

The line is fixed text: a cat's revenge for the bell its human clipped
onto its collar. Nothing is generated, fetched or read from outside this
file; the program only writes the line to the output directory.

Usage:
    python3 main.py

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set,
otherwise to /output/entry.txt (creating the directory if needed).
Standard library only. Deterministic: both runs write identical bytes.
"""

import os
from pathlib import Path

LINE = (
    "She put a bell on my collar to stop me sneaking up on her, "
    "so now I ring it on purpose at 3 a.m."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"Wrote entry.txt ({len(LINE)} characters) to {target}")


if __name__ == "__main__":
    main()

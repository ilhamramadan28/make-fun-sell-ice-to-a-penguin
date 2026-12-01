#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single pitch line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
The pitch sells ice to a penguin as luxury comfort for waddling feet --
not as cold, snow or fish, the angles a hundred other lines will use.
"""
import os

LINE = (
    "Ten thousand miles on bare rock, and your feet never once "
    "complained -- this ice is the memory-foam insole your ancestors "
    "only dreamed of. Today: buy one cube, take the glacier."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

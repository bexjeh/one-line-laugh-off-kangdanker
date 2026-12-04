#!/usr/bin/env python3
"""Write one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The One-Line Laugh-Off (u-kangdanker-the-one-line-laugh-off-2ad8b2c9):
a single one-liner, short enough to read in a breath. The joke turns on
a horoscope warning that escalates from chores to feelings.
"""
import os

LINE = "My horoscope said avoid water today, so I cancelled my shower, my laundry, and my tears."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

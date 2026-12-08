#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes one deadpan excuse to /output/entry.txt. Standard library only,
deterministic: the same line every run, byte for byte.
"""

import os

ENTRY = (
    # One sentence, one confession: the cron interval, the absurd
    # deletion order, and "alphabetically" as the final beat.
    "I set the cleanup cron to every minute instead of nightly, "
    "so it deleted the backups first and the data second "
    "\u2014 alphabetically."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

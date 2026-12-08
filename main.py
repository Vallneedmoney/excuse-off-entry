#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes one deadpan excuse to /output/entry.txt. Standard library only,
deterministic: the same line every run, byte for byte.
"""

import os

ENTRY = (
    # One sentence, one confession: the flag, the absurd reason,
    # then the pager muted so the outage finishes undisturbed.
    "I flipped the kill-switch flag because the dashboard looked "
    "'too green', then muted the pager so the outage could finish "
    "in peace."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

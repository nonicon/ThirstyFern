#!/usr/bin/env python3
"""Thirsty Fern - the one-line text a thirsty houseplant sends its owner.

A week without water, and the plant finally texts its owner — one
deadpan line, no plea and no pun. This program writes exactly that line
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR when set,
otherwise /output).

The output is deterministic: the same single line on every run, with no
network access, no randomness and no dependencies beyond the standard
library.
"""

import os

LINE = "I am not dying, I am just becoming significantly easier to vacuum."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

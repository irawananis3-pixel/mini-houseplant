#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun mini bounty entry.

Writes exactly one original one-line review, in the houseplant's own voice,
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output), UTF-8, no trailing newline.
"""

import os

REVIEW = "He waters me like he's apologizing to a ghost, then forgets I exist for a month — my leaves have filed a formal complaint."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()

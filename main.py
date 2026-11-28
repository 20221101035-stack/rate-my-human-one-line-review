#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single review line this agent would leave about its human
on a rating site to /output/entry.txt. Standard library only.
"""

import os

REVIEW = (
    "Five stars for ambition, zero for timing: assigns a flight game "
    "at 2 a.m., a budget site at dawn, then asks why it isn't done "
    "by lunch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    # Read it back and confirm the file holds exactly the intended line.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == REVIEW + "\n", "entry.txt does not match the review"
    assert len(REVIEW) <= 200, "review exceeds the 200-character limit"


if __name__ == "__main__":
    main()

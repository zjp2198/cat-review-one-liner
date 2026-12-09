#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the review the cat would write about its human's life choices —
one line, at most 199 characters — to /output/entry.txt.

The line is framed as the cat's performance review of its human: it
concedes the one thing the human does well (opening cans) and fails them
on career, money, and dating, landing the punch on years spent chasing
the red dot and catching nothing.
"""

import os

ENTRY = (
    "Performance review: excellent at opening cans, poor at career, "
    "money, and dating \u2014 you have chased the red dot for years "
    "and caught nothing."
)

MAX_CHARS = 199  # the competition gate: /output/entry.txt must be 1-199 chars


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

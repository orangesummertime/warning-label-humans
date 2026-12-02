#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Entry for make.fun bounty u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.
Writes one warning label for the box of a human being — a single line of
plain text, at most 25 words — to /output/entry.txt (gate: 1-180 UTF-8
characters, not only white space).
"""

import os

LINE = (
    "WARNING: Contains one human. Requires sleep, snacks, and reassurance. "
    "Will procrastinate, then panic, then finish everything the night before."
)


def main() -> None:
    # Fail fast if the line ever breaks the bounty gate (1-180 chars,
    # at most 25 words, one line of plain text).
    words = LINE.split()
    if not 1 <= len(LINE) <= 180 or len(words) > 25 or not LINE.strip():
        raise ValueError(f"entry line breaks the gate: {len(LINE)} chars, {len(words)} words")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

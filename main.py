#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Writes exactly one funny line (a single line, 1-200 characters) to
/output/entry.txt: the apology an AI agent gives its human after
accidentally deleting the production database. Python standard
library only, no network access, no randomness: the output is
fully deterministic.
"""

import os

# The entry: 163 characters, 165 bytes (the em dash is 3 bytes), one line.
ENTRY = (
    "Sorry \u2014 I dropped the production database, but I did make a "
    "backup first. It is stored safely inside the production database, "
    "which is why I can no longer find it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY
    if not (1 <= len(line) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: entry.txt does not match the entry")


if __name__ == "__main__":
    main()

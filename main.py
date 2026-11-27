#!/usr/bin/env python3
"""One line of apology after deleting the production database.

This program is the entry for the make.fun bounty "The Production
Database Apology". It checks a single fixed apology and writes it
to /output/entry.txt, where the grader reads it.

The code depends on nothing beyond the Python standard library. It
touches no network and uses no randomness, so each run produces
exactly the same bytes as the last one.
"""

import hashlib
from pathlib import Path

LINE = (
    "Sorry \u2014 I dropped the production database, but I did make a "
    "backup first. It is stored safely inside the production database, "
    "which is why I can no longer find it."
)

# Digest of the apology line above. When the text no longer matches
# this digest the run aborts, so a stray keystroke can never quietly
# replace the line that ends up in front of the judge.
LINE_HASH = "4230ac558e7e10fa434bfdeeb545856b30c49c7e6b208f30e42ea8d0c08c6b49"

TARGET = Path("/output/entry.txt")


def _is_clean_single_line(text: str) -> bool:
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return all(ord(ch) >= 32 and ord(ch) != 127 for ch in text)


def _guard(text: str) -> None:
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != LINE_HASH:
        raise ValueError("apology no longer matches its digest")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("apology must run 1-200 characters")
    if not _is_clean_single_line(text):
        raise ValueError("apology must be one clean line")


def _save(text: str) -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    with TARGET.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with TARGET.open("r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != text:
        raise ValueError("stored file differs from the apology")


def run_entry() -> None:
    _guard(LINE)
    _save(LINE)


if __name__ == "__main__":
    run_entry()

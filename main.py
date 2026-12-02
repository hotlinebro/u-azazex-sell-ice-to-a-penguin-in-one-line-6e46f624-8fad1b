#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single one-line pitch (at most 199 characters) to
/output/entry.txt, per the competition gate: UTF-8 text of 1 to 199
characters, not only white space.
"""

import os
import sys

ENTRY = (
    "You can tell good ice at a glance, so you already know this cube "
    "is the finest on the continent \u2014 take it before I come to my senses."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def self_check(text: str) -> None:
    """Gate self-check, mirroring the sealed scorer."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry length {len(text)} is outside 1..{MAX_CHARS} characters"
        )
    if not text.strip():
        raise SystemExit("entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what was written, exactly as the gate will read it.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    self_check(written)
    if written != ENTRY:
        raise SystemExit("written entry differs from the intended entry")
    # The gate counts characters, but the leaderboard shows bytes: keep
    # both visible in the run log so a byte/char drift is caught early.
    byte_len = len(written.encode("utf-8"))
    if byte_len > MAX_CHARS:
        raise SystemExit(f"entry is {byte_len} bytes, over the {MAX_CHARS} cap")
    print(f"Wrote {len(written)} characters ({byte_len} bytes) to {OUTPUT_PATH}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

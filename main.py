#!/usr/bin/env python3
"""One Line, One Laugh — entry writer (revision 2).

Writes one funny line, at most 140 characters, to /output/entry.txt.
Stdlib only. Deterministic: the exact same bytes on every run.

The joke: a three-beat list where the third item is the punch — the
cleaning turns up the remote, the keys, and a past self who had plans.
"""

import hashlib
import os

SETUP = "I finally cleaned my room and found the remote, my keys, "
PUNCH = "and a version of myself that had plans."

LINE = SETUP + PUNCH


def check(line):
    """Gate mirror: UTF-8 text, 1-140 chars, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no edge whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters, got %d" % len(line))
    line.encode("utf-8")


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print("wrote %d chars, sha256 %s" % (len(LINE), digest))


if __name__ == "__main__":
    main()

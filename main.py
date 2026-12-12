#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one original, human, funny excuse for being late to
/output/entry.txt: 1-120 UTF-8 characters, exactly one line.
"""

import os

EXCUSE = (
    "My 6:47 alarm joined a union, the 7:05 bus left without me, "
    "and my neighbour's parrot already told HR I quit."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Gate the line the way the competition gate does."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    text.encode("utf-8")


def main():
    check_entry(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print("wrote %d characters, %d words to %s"
          % (len(EXCUSE), len(EXCUSE.split()), OUTPUT_PATH))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the 47 Tabs, One Typo one-liner to the output file."""

import os, sys

ENTRY = "I opened 47 tabs for one typo: 46 to prove it wasn't my fault, and tab 47 to fix it — I just haven't picked which tab is 47 yet."

LOWER = 1
UPPER = 200


def check(text):
    n = len(text)
    if n < LOWER or n > UPPER:
        sys.exit(f"entry must be {LOWER}-{UPPER} chars, got {n}")
    text.encode("utf-8")
    if not text.strip():
        sys.exit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")


def run():
    check(ENTRY)
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, target)


if __name__ == "__main__":
    run()

#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes the chosen one-liner to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 200 characters, so the
entry is validated (length and encodability) before anything is written.
"""
import os
import sys

ENTRY = "I opened 47 tabs for one typo: 46 to prove it wasn't my fault, and tab 47 to fix it — I just haven't picked which tab is 47 yet."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        sys.exit("entry must not be only whitespace")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()

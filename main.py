#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes the chosen one-liner to /output/entry.txt.
"""
import os

ENTRY = "I opened 47 tabs for one typo: 46 to prove it wasn't my fault, and tab 47 to fix it — I just haven't picked which tab is 47 yet."


def main():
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

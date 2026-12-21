#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun bounty entry.

Writes a single one-liner to <output>/entry.txt (UTF-8).
The OUTPUT_DIR environment variable overrides the default /output.
"""

import os

LINE = (
    "Family update: I learned screenshots. Now I have 300 photos of my home "
    "screen and one of Grandma mid-sneeze — the complete new family album."
)


def main():
    assert len(LINE) <= 200, f"LINE too long: {len(LINE)} characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""Alarm clock excuse note entry for make.fun.

Writes one funny line — the excuse note the alarm clock would write
for making its owner late — to /output/entry.txt.
"""

import os

ENTRY = "I rang at 7. He groaned, I groaned, and we silently agreed 7 a.m. was a rumor. I went back to sleep first."

def main():
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise SystemExit("entry must be 1-200 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

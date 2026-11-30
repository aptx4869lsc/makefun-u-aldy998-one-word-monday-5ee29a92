#!/usr/bin/env python3
"""One Word Monday entry.

Writes a single word that sums up a Monday to /output/entry.txt.
"""
import os

ENTRY = "heavy"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# rev 6

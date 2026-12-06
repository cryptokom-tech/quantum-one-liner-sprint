"""Quantum One-Liner Sprint entry.

Writes one quantum-comedy line to /output/entry.txt: the observer who
finally opened Schrödinger's box and now shares the cat's fate. The
line is 70 characters, inside the 1-280 gate.
"""

import os
import sys

MAX_CHARS = 280

ENTRY = "I finally checked on the cat. Now we both have to live with what I saw."


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

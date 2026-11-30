#!/usr/bin/env python3
"""One-Line Tech Roast: write a single roast line to /output/entry.txt.

Deterministic and offline: the entry text is one fixed string, written
byte for byte. Standard library only; no network, no randomness.
"""

import os

ENTRY = "I read all 47 pages of the update's terms \u2014 the update read me back."


def main():
    # Self-check against the sealed gate: 1 to 160 characters, not blank.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

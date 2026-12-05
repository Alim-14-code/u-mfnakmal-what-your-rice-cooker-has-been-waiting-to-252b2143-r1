#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt (program/v1).
Stdlib only; no network, no input files.
"""

import os

ENTRY = (
    # The cooker's confession, held in for nine years on the counter.
    "Nine years I clicked from cook to warm and said nothing. "
    "Tonight I confess: I burned the bottom on purpose, "
    "just so you'd notice me."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

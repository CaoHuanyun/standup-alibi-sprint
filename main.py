#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt and prints it to stdout. No network, no input,
fully deterministic.
"""

import os

ENTRY = (
    "I missed standup because my badge opened every door in the building "
    "except the meeting room, which has apparently seceded from the office."
)


def main():
    # Gate: 1-180 chars, not only whitespace, single line, no trailing newline.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

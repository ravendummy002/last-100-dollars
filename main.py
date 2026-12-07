#!/usr/bin/env python3
"""What I'd do with my last $100, in one line.

Writes a single original answer to /output/entry.txt.
"""

import os

LINE = (
    "I'd spend my last $100 commissioning an oil portrait of my empty wallet, "
    "frame it, and hang it above the couch so I never forget the day I chose "
    "art over groceries."
)


def main():
    # Gate guard: the entry must be 1-280 chars, one line, not blank.
    assert 1 <= len(LINE) <= 280, "entry length out of gate"
    assert "\n" not in LINE and LINE.strip() == LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

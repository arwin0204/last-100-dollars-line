#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun bounty entry.

Writes a single line (at most 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.

Deterministic, standard library only, no network access.
"""

import os

# The entry answers the bounty literally: the last $100 goes to a week's
# groceries for the family, not to a gadget or a gamble — the closing
# contrast (empty fridge vs. empty wallet) is the reason it sticks.
ENTRY = (
    "My last $100 buys a week's groceries \u2014 rice, eggs, chicken, and milk "
    "\u2014 for my wife and kids, because I've been broke before, and an empty "
    "fridge hurts a lot louder than an empty wallet."
)


def main() -> None:
    entry_line = ENTRY.strip()
    assert 1 <= len(entry_line) <= 280, f"entry is {len(entry_line)} chars, must be 1-280"
    assert "\n" not in entry_line, "entry must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry_line)


if __name__ == "__main__":
    main()

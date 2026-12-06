#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. The sentence is the entire entry: one sentence,
at most 200 characters, a call with a spine, not a forecast memo.
"""

import os

ENTRY = (
    "In 2027, Bitcoin crosses $250,000 while your bank still charges you "
    "$35 to move your own money in three business days."
)


def main():
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Exactly one sentence: a single terminal full stop, no abbreviations.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()

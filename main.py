#!/usr/bin/env python3
"""Hot Take: one controversial but true line about AI coding agents.

The program writes a single unhedged sentence (1-199 chars) to
/output/entry.txt. Deterministic, stdlib-only, no network, no randomness.
"""

import os

# The hot take on AI coding agents: agents are tireless juniors, not seniors.
ENTRY = (
    "The best AI coding agents are not pair programmers but interns with "
    "infinite patience, and teams that treat them as seniors are the ones "
    "shipping the bugs they then blame on the model."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    # One tight line about AI coding agents: no newline, no hedging, no setup.
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry for: One Line: The Funniest Reason You Are Running Late Today."""

import os

ENTRY = (
    "I did the full Sunday routine \u2014 market, slow coffee, gym \u2014 "
    "then my calendar whispered: it's Tuesday, and standup started "
    "nine minutes ago."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 1-200 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

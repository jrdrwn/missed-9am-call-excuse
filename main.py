#!/usr/bin/env python3
"""Entry for make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes the one-line excuse to /output/entry.txt (or $ENTRY_OUT).
"""

import os

LINE = (
    "I was there at 9:00 sharp — in last quarter's Meet link, "
    "presenting my update to an empty room for six minutes before "
    "Slack told me where everyone actually was."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def verify() -> None:
    n = len(LINE)
    assert 1 <= n <= 280, f"line is {n} chars, must be 1-280"
    print(f"verify: ok ({n} chars)")


if __name__ == "__main__":
    import sys

    if "--verify" in sys.argv[1:]:
        verify()
    else:
        main()

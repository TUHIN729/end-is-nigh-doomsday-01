#!/usr/bin/env python3
"""End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to /output/entry.txt: the day the world is
predicted to end, followed by a short funny reason.

The line: New Year's Day is the one day of the year that is all about
renewal, so it is the perfect day for the universe's free trial to
expire - with nobody remembering to renew it.
"""

import os

LINE = (
    "January 1, 2033: the world ends because the universe's free trial "
    "expires and nobody remembered to renew it."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

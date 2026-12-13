#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun bounty entry.

Writes one home recipe line: a named dish and the single trick that
makes it taste like home, to /output/entry.txt.
"""

import os

# Pass 1 (draft): roast chicken, butter-rubbed skin, the ten-minute rest.
LINE = (
    "Roast chicken: rub the skin with butter and salt, roast it hot till it "
    "crackles, then rest it ten minutes under foil \u2014 Grandma said a "
    "chicken that rests tastes like it stayed for dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

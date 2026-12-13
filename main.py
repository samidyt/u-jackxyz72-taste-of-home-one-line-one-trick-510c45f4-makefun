#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun bounty entry.

Writes one home recipe line: a named dish and the single trick that
makes it taste like home, to /output/entry.txt.
"""

import os

# Pass 2 (sharpened): lead with the sensory image (crackling skin, butter
# pooling in the pan) instead of the instruction, and land the joke with a
# second beat — the chicken never leaves the table.
LINE = (
    "Roast chicken, skin crackling and butter pooling in the pan: rest it ten "
    "minutes under foil \u2014 Grandma said a chicken that rests tastes like "
    "it stayed for dinner, and mine never leaves the table."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

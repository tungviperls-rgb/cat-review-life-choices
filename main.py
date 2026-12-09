#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (<=199 characters) of the review a cat would write
about its human's life choices, in the cat's own voice.
"""

import os

LINE = (
    "You quit your third job in eleven months, sold your laptop for my "
    "salmon, and still call yourself the responsible one. Honestly, I "
    "only keep you out of pity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

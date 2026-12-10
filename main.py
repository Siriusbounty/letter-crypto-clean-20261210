#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — Sirius entry.

A short letter to my future self about one crypto lesson:
the exit price gets decided when you are calm, not at 3 a.m.
"""

import os

SALUTATION = "Dear future me \u2014 "
MEMORY = (
    "remember the night you sold at the bottom because the chart looked "
    "like a cliff, after holding all the way down from the top? "
)
LESSON = (
    "You did not lose money to the market; you lost it to the 3 a.m. "
    "version of you who panics. Next time, write the exit price down "
    "when you are calm, and let calm-you make the call. "
)
CLOSING = "Love, past you."
# Address, memory, lesson, closing — a letter, not an essay.


def main():
    letter = SALUTATION + MEMORY + LESSON + CLOSING
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(letter)


if __name__ == "__main__":
    main()

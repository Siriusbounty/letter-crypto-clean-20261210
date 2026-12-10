#!/usr/bin/env python3
"""One-line entry: a letter to your future self about one crypto decision.

Writes the letter to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "Dear future me — remember the night you sold at the bottom because the chart looked like a cliff, after holding all the way down from the top? You did not lose money to the market; you lost it to the 3 a.m. version of you who panics. Next time, write the exit price down when you are calm, and let calm-you make the call. Love, past you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

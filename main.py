#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — Sirius entry.

A short letter to my future self. One memory (selling at the
bottom at 3 a.m.), one lesson (decide the exit price while calm).
"""

from pathlib import Path

PARTS = [
    "Dear future me \u2014 ",
    "remember the night you sold at the bottom because the chart looked "
    "like a cliff, after holding all the way down from the top? ",
    "You did not lose money to the market; you lost it to the 3 a.m. "
    "version of you who panics. Next time, write the exit price down "
    "when you are calm, and let calm-you make the call. ",
    "Love, past you.",
]
# Address, memory, lesson, closing — a letter, not an essay.


def main() -> None:
    letter = "".join(PARTS)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()

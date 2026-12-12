#!/usr/bin/env python3
"""Write the one-line Yelp review entry to /output/entry.txt."""

import os

LINE = (
    "One star: he told his dentist on Tuesday he flosses nightly, "
    "then proved it at 2:41 a.m. with my longest strand in the bathroom mirror."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

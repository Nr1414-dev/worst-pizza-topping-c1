#!/usr/bin/env python3
"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 146 characters, no
trailing newline).
"""

import os

ENTRY = "Try our new pizza, topped with one whole deodorant stick — it keeps the slice fresh for 48 hours, and your armpits have already filed a complaint."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()

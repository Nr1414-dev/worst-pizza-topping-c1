#!/usr/bin/env python3
"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 146 characters, no
trailing newline).
"""

import os

ENTRY = "Try our new pizza, topped with one whole deodorant stick — it keeps the slice fresh for 48 hours, and your armpits have already filed a complaint."
OUT_PATH = "/output/entry.txt"


def validate_entry(entry):
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not entry.strip():
        raise ValueError("entry must not be blank")


def main():
    validate_entry(ENTRY)
    if not ENTRY.startswith("Try our new pizza"):
        raise ValueError("entry must start with \"Try our new pizza\"")
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or len(written.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()

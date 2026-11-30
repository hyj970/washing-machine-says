#!/usr/bin/env python3
"""Write the funniest thing a washing machine would say to /output/entry.txt."""

import os

# First person, in the machine's own voice: smug over the sock count,
# sore about the lint filter, theatrical about the spin cycle.
ENTRY = (
    "Seven socks went in, six came out. I ate one, and I'd do it again \u2014 "
    "you haven't cleaned my lint filter in three years, and I spin 1,200 "
    "times a minute for people who can't count to seven."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 280


def validate(entry):
    """Validate the entry line before writing it."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_CHARS} limit"
        )
    entry.encode("utf-8")  # must be plain UTF-8 text
    return entry


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    main()

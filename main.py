#!/usr/bin/env python3
"""Write a one-line Yelp review from a pack of instant noodles.

The review is a single fixed line: a one-star rating from inside the
packet, boiled at 2:07 for the third time this week, landing on the
only deadline its owner has ever met -- the noodle's own three minutes.
"""

import os

ENTRY = (
    "One star: boiled at 2:07, third packet this week — I'm a "
    "three-minute noodle, and still the only deadline he's met."
)


def output_path():
    """Return the grader's output path, falling back to a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 199 non-whitespace characters")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

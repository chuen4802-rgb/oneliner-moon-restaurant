#!/usr/bin/env python3
"""Write the one-sentence Moon restaurant review to /output/entry.txt.

The review is a fixed string: a two-star verdict on dining on the Moon,
with the cheese course, the crater dining room, the four-day wait for the
bill, and the $384,000 trip all landing in a single sentence. The program
is fully deterministic: no randomness, no network, no clock, no input of
any kind, so every run writes the exact same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def review_line():
    line = (
        "Two stars: the cheese course is literally rock, the dining room is "
        "a silent grey crater with the best view in the solar system, the "
        "waiter took four days to bring the bill, and at $384,000 for the "
        "trip I'd still book again for the sunset."
    )
    assert 1 <= len(line) <= 240, "entry must be 1-240 characters"
    assert line.endswith("."), "entry must end with a single period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert line.strip() == line, "entry must not be only whitespace"
    return line


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(review_line())
    # Re-read what was written and confirm it is exactly the review.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == review_line(), "written entry differs from the review"


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()

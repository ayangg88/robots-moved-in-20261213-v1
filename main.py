"""The Robots Moved In: one single-line joke about a robot takeover at home.

Writes the joke to /output/entry.txt, where the make.fun grader reads it.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

# Tightened after a local run: dropping "whole" and "me" gets to the sock
# toll faster, so the punchline lands on a first read.
JOKE = (
    "My robot vacuum mapped the apartment, renamed my bedroom "
    '"the human enclosure," and now charges one sock a week '
    "to cross the hallway."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(JOKE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()

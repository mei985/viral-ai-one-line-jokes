#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt."""

import os

JOKE = "My AI apologized for hallucinating, then hallucinated a second apology to apologize for the first one."


def write_joke(path):
    # The joke is a single line; the trailing newline is just the file's
    # line terminator, not part of the joke itself.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


def main():
    write_joke("/output/entry.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cat's One-Star Review — make.fun bounty entry.

Writes the house cat's one-star review of its owner's work-from-home
setup to /output/entry.txt, the judged artifact for bounty
u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
("One-Star Review, Written by the Cat").

The review is a single line, about twenty words: the cat's verdict on
a human who is home all day yet never available, with the laptop
stealing the lap and dinner served late.
"""

import os

# The entry: one line, written in the voice of the house cat.
ENTRY = (
    "One star. He works from home yet is somehow never home for me. "
    "Desk fine, lap taken, dinner seven minutes late."
)


def write_entry(output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()

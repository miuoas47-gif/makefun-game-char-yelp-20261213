#!/usr/bin/env python3
"""One-line Yelp review from a game character about their player."""

import os

ENTRY = (
    "★★☆☆☆ Would not be played again: skips cutscenes, loots my corpse "
    "for 3 gold, hoards 400 potions unused, respawns me into lava, "
    "then blames my hitbox."
)


def validate(text):
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

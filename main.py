#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt. The excuse is a
constant: the program is deterministic, so every run writes the same text.
"""

import os

# The excuse. Specific, vivid, punchline-shaped: a heartfelt reply, ruined
# by a cat, edited down to its most honest form.
EXCUSE = (
    "I read all three paragraphs and drafted a heartfelt reply, "
    "but my cat sat on my phone and edited it down to its most "
    "honest form: k."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"excuse must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be readable
    # by everyone, not just its owner.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

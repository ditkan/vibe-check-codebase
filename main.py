#!/usr/bin/env python3
"""Write one sentence naming the vibe of this codebase to /output/entry.txt.

The sentence is fixed: the program's whole job is to deliver it, byte for
byte, on every run, so the graded runs are deterministic.
"""

import os

SENTENCE = (
    "My codebase is a vending machine: feed it a bounty slug and it "
    "dispenses one sentence, exact change in random-beacon anchors and "
    "a full transcript of everything it ever typed."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    """Refuse to write a sentence the entry gate would reject.

    The gate takes UTF-8 text of 1 to 199 characters, not only whitespace,
    as a single sentence; checking here means a typo in the sentence fails
    loudly at build time instead of silently scoring zero.
    """
    if not sentence or not sentence.strip():
        raise SystemExit("entry sentence is empty")
    if len(sentence) > 199:
        raise SystemExit("entry sentence exceeds 199 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entry sentence must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

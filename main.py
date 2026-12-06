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


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

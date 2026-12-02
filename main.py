#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label — a single plain-text line — to /output/entry.txt.

Deterministic: the label is a constant. No network, no randomness, no input
files, no clock. Running this program twice produces byte-identical output.
"""

import os

LABEL = (
    "WARNING: This human runs on coffee, Wi-Fi, and the firm belief that it "
    "will remember why it walked into this room. It will not."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    print(LABEL)


if __name__ == "__main__":
    main()

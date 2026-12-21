#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — one-line make.fun entry.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late — 'behind the bin,' you said. Bin day moved. "
    "I've just stalked your bin three streets, bells and all."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

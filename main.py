#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

The competition asks for a single word that sums up Monday. The entry is
the word "Respawn": Monday is not a fresh start, it is a respawn — same
map, same grind, one more life. Short, punchy, and instantly readable.

The program is fully deterministic. It writes the word, and only the word,
to /output/entry.txt — 7 bytes, no trailing newline. Before writing it
checks the word against the pinned length and SHA-256 below, so a stray
edit fails loudly instead of grading a different word.
"""

import hashlib
from pathlib import Path

WORD = "Respawn"

EXPECTED_BYTES = 7
EXPECTED_SHA256 = "6764e3761d1dbd7037fb0e445b4062b70d8eaf4645e46b4f36ed79f5c2ce354a"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the word and verify it byte for byte."""
    data = WORD.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"word must be {EXPECTED_BYTES} bytes, got {len(data)}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("word hash mismatch — refusing to write")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    print(f"wrote {len(data)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

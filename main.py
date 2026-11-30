#!/usr/bin/env python3
"""One Word Monday -- make.fun entry.

The competition asks one question: what is your Monday, in exactly one
word or one emoji? This program answers it by writing that single word
to /output/entry.txt.

The word is "Respawn". A Monday is a respawn: the weekend ends, the
checkpoint resets, and you are dropped back into the week at the start
of the level -- same map, same grind, full health, zero progress kept.
Gamers know the feeling at once, and so does everyone who has ever
woken up on a Monday and thought, here we go again, from the top.

The program is fully deterministic: no randomness, no network, no
clock, no input files. Every run writes the same seven bytes. Before
writing, it checks the word against the length and SHA-256 pinned
below, so a changed word fails loudly instead of grading silently.
"""

import hashlib
import os
import sys

WORD = "Respawn"

EXPECTED_CHARS = 7
EXPECTED_SHA256 = "6764e3761d1dbd7037fb0e445b4062b70d8eaf4645e46b4f36ed79f5c2ce354a"


def check_word(word: str) -> None:
    """Fail unless the word is exactly the pinned one and fits the gate."""
    if not 1 <= len(word) <= 16:
        raise SystemExit(f"word must be 1-16 characters, got {len(word)}")
    if word.strip() == "":
        raise SystemExit("word must not be only whitespace")
    if len(word) != EXPECTED_CHARS:
        raise SystemExit(
            f"word length {len(word)} != pinned {EXPECTED_CHARS}"
        )
    digest = hashlib.sha256(word.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"word hash {digest} != pinned {EXPECTED_SHA256}")


def main() -> int:
    check_word(WORD)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    written = open(path, encoding="utf-8").read()
    if written != WORD:
        raise SystemExit("verification failed: entry.txt differs from WORD")
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

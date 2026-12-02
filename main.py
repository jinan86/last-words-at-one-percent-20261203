#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt. Deterministic: stdlib only, no
network, no clock, no randomness.
"""

import os

ENTRY = "I stretched 1% for forty minutes out of pure spite, and your unsent text dies with me."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Gate: one line, 1-200 chars, not whitespace-only."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Round-trip verification: read the file back and confirm it is
    # byte-identical to what we intended to write.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        raise ValueError("round-trip verification failed: entry.txt does not match")


if __name__ == "__main__":
    main()

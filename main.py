#!/usr/bin/env python3
"""Broken New Year resolution one-liner for the make.fun bounty.

Joke mechanics: the midnight dessert ban survives exactly one minute,
then gets legally reclassified as breakfast in a friendlier timezone --
self-deception with a boarding pass.
"""

import os
from pathlib import Path

# Finalized sentence; do not reword, only the surrounding code changes.
ENTRY = (
    "My resolution was no dessert after midnight; I broke it at 12:01 "
    "with cheesecake and called it breakfast in another timezone."
)
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def normalize(text: str) -> str:
    """Flatten incidental whitespace into single spaces."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Check the one-line and length rules, returning the clean entry."""
    cleaned = normalize(text)
    if not cleaned:
        raise ValueError("entry is empty after whitespace normalization")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("entry contains control characters")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def build_entry() -> str:
    """Produce the validated final line."""
    return validate(ENTRY)


def write_entry(line: str) -> Path:
    """Write the line to MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()

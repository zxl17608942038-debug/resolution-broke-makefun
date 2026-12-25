#!/usr/bin/env python3
"""Broken-resolution one-liner for the make.fun bounty.

Revision: midnight dessert ban, broken at 12:01, legally reclassified
as breakfast in a friendlier timezone.
"""
import os
from pathlib import Path

ENTRY = (
    "My resolution was no dessert after midnight; I broke it at 12:01 "
    "with cheesecake and called it breakfast in another timezone."
)
MAX_CHARS = 160


def validate(text: str) -> str:
    cleaned = " ".join(text.split())
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry length {len(cleaned)} outside 1..{MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

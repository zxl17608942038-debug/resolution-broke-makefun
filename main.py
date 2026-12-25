#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line - one-liner for the make.fun bounty.

No dessert after midnight, broken at 12:01, rebranded as breakfast in another timezone.
"""
import os
from pathlib import Path

LINE = 'My resolution was no dessert after midnight; I broke it at 12:01 with cheesecake and called it breakfast in another timezone.'
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())

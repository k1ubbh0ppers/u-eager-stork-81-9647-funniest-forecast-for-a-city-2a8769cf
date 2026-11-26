#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Emits one invented-city weather forecast to /output/entry.txt.
The forecast itself is a single line of 97 characters; the file holds
exactly that line, with no trailing newline. Standard library only,
no network, no files read: two runs write identical bytes.
"""

import os
import sys
from pathlib import Path

HEAD = "Good morning, Nullemburg: 8 degrees, fog until noon, and a 100% "
TAIL = "chance of d\u00e9j\u00e0 vu all over again."
FORECAST = HEAD + TAIL

LIMIT = 120


def problems(text: str) -> list:
    """Return every gate problem with the text, or an empty list."""
    found = []
    if not 1 <= len(text) <= LIMIT:
        found.append("line must be 1-120 characters, got %d" % len(text))
    if not text.strip():
        found.append("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    return found


def emit(text: str) -> int:
    bad = problems(text)
    if bad:
        print("invalid entry: " + "; ".join(bad), file=sys.stderr)
        return 1
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(text)
    print(f"characters: {len(text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit(FORECAST))

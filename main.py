#!/usr/bin/env python3
"""Blue Thermos — one unsent text message, written to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Dad, I kept your blue thermos from the hospital cafeteria for "
    "three years because returning it meant admitting you weren't coming "
    "back for it, and I still make tea in it every Sunday, waiting for "
    "you to say it's too weak."
)


def main() -> None:
    # Gate: one sentence, 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

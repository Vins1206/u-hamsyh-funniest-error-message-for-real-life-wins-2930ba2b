#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (max 25 words, with a
realistic error code) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "ERR_UNEXPECTED_ITEM: Self-checkout panicked, weighed your patience, "
    "found it three grams too heavy, and called for assistance."
)


def main() -> None:
    # Gate, checked before writing: one sentence, at most 25 words,
    # 1-180 characters. Fail loudly instead of shipping an invalid entry.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    assert 1 <= len(ENTRY) <= 180, "entry exceeds 180 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

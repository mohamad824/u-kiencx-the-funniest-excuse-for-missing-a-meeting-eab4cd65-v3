#!/usr/bin/env python3
"""Entry generator: one funny excuse sentence for missing a meeting."""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 20
MAX_CHARS = 150

BEATS = (
    "Sorry, I joined another Project Falcon meeting",
    "took notes on their twelve missing forklifts",
    "and volunteered to lead the search",
)


def validate(sentence: str) -> str:
    words = sentence.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count out of range: {len(words)}")
    if len(sentence.encode("utf-8")) + 1 > MAX_CHARS:
        raise ValueError("sentence plus newline exceeds character limit")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("expected one sentence ending in a full stop")
    if "\n" in sentence or "  " in sentence:
        raise ValueError("sentence must be single-line with single spaces")
    return sentence


def compose_excuse() -> str:
    return validate(", ".join(BEATS) + ".")


def main() -> int:
    sentence = compose_excuse()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

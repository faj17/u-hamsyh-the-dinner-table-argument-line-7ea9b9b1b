#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, funny sentence.

Writes a single unpopular food opinion to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

ENTRY = "Nobody actually likes turkey \u2014 we just pretend to because the stuffing needs something dry to sit next to."

MAX_CHARS = 180
MAX_WORDS = 25


def build_entry() -> str:
    """Return the entry line exactly as it must appear in entry.txt."""
    return ENTRY


def check_non_empty(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")


def check_length(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def check_word_count(text: str) -> None:
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, over the {MAX_WORDS} cap")


def validate(text: str) -> None:
    """Enforce the gate: 1-180 chars, one line, at most 25 words."""
    check_non_empty(text)
    check_length(text)
    check_single_line(text)
    check_word_count(text)


def main() -> None:
    text = build_entry()
    validate(text)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {len(text.split())} words to /output/entry.txt")


if __name__ == "__main__":
    main()

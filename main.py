#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years.

The line was chosen from three candidates by pairwise comparison against
the judging brief: a concrete Moon-specific observation (the tides it
pulls, the lights it watches blink on), wit with a quietly devastating
sting, and quotability -- not generic poetry.
"""

from pathlib import Path

# The Moon's review, built from its two halves: what the Moon did for
# Earth (pulled its oceans for four billion years), and how Earth repaid
# it (light pollution so bright humanity can no longer see the Moon).
SERVICE = "I pulled your oceans for four billion years"
REPAYMENT = (
    "you repaid me by lighting up the night so bright "
    "you cannot even see me anymore"
)

LINE = f"{SERVICE}; {REPAYMENT}."


def validate(line: str) -> None:
    """Check the line against the competition gate, one rule at a time."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.strip() != line:
        raise ValueError("entry must not start or end with whitespace")
    if not line.isascii():
        raise ValueError("entry must be plain English (ASCII)")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")


def main() -> None:
    """Validate the line against the competition gate and write it out."""
    validate(LINE)
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

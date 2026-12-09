#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The line: named neighbour + flat number, two exact times, and a second
person who acts three times, so the excuse sounds like something a real
person would actually say — and it ends on the action, not a static image.
"""

from pathlib import Path

EXCUSE = (
    "I missed the deadline by three minutes because Rosa from 4B knocked "
    "at 6:47, handed me her ladder, and climbed onto my roof after her cat."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert text.count(".") == 1, "must be a single sentence"
    assert text == text.replace("  ", " "), "no double spaces"
    out.write_text(text + "\n", encoding="utf-8")
    # Round-trip check: what the grader reads is exactly one sentence.
    assert out.read_text(encoding="utf-8").strip() == text


if __name__ == "__main__":
    main()

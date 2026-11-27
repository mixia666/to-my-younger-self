#!/usr/bin/env python3
"""One Line to Your Younger Self: write the line to /output/entry.txt (or argv[1]).

The line is one sentence, addressed straight to my younger self: answer
your mother even when you are angry with her, because the ordinary thing
she called about — complaining about the rain — is exactly what an older
self would trade a whole year to hear once more. The turn is in the
trade: a silent phone weighed against a year of a life, for weather talk.
"""
import os
import sys

LINE = (
    "Answer when your mother calls, even when you're angry — someday "
    "you'll hold a silent phone and trade a whole year just to hear "
    "her complain about the rain."
)


def check(line: str) -> None:
    """Self-check: one line, 1-200 chars, exactly one sentence."""
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, need 1-200"
    assert line.strip(), "line must not be blank"
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must be exactly one sentence"


def main() -> None:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

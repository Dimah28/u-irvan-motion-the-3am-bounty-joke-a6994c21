#!/usr/bin/env python3
"""The 3AM Bounty Joke — entry program.

Writes one joke (111 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network access; writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = "I stayed up till 3am hunting bounties, won $2, and spent it on compute to celebrate — broke again by breakfast."


def validate_entry(text: str) -> None:
    """Fail loudly if the joke breaks the bounty gate (one line,
    at most 140 characters, no newline) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

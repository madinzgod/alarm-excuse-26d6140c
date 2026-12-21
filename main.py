#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v8: he actually obeyed the alarm and got up. The failure
is pure misplaced kindness — the still-warm bed looks abandoned,
so half-asleep logic turns going back into loyalty: nobody
should have to wake up alone, not even the bed.
"""

import os
from pathlib import Path

# Revision: "still warm" makes the bed a character, "sorry for
# itself" gives it feelings, "wake alone" flips who needs waking.
LINE = (
    "I got up, but the bed was still warm and looked sorry "
    "for itself, so I went back so it wouldn't wake alone."
)


def write_entry() -> Path:
    """Write the single line to entry.txt under the output directory."""
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

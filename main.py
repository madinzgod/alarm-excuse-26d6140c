#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v5: he actually obeys the alarm — sits up like a responsible
adult — and that tiny victory is what defeats him. Pride, then a
celebration lie-down, then sleep. Self-sabotage in three beats, no
gadget, no stock gag, and the most human of the set.
"""

import os
from pathlib import Path

# Revision: end on "won" — the celebration quietly becomes a contest
# against the alarm, and he is proud of the wrong result.
LINE = (
    "I sat up like a responsible adult, felt so proud of myself, "
    "I lay back down to celebrate — and won."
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

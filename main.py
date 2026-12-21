#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle: the excuse is blurted half asleep, so it needs a believable
little scene first and a lazy twist second. Dream-me does the whole
morning routine; real-me claims a supervisory role from bed. No dead
phone, no broken alarm, no plain snooze gag.
"""

import os
from pathlib import Path

# Revision: cut "commuted" — showered already sells the routine, and
# the shorter setup lands the supervise-from-bed payoff faster.
LINE = (
    "In my dream I got up and showered. Dream-me handled the morning, "
    "so real-me stayed in bed to supervise."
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

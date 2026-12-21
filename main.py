#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v6: blame the wall. He hears the alarm clearly and assigns it
to the neighbour, then spends the morning in bed judging them for
not getting up — smugness as the excuse, and the judgement is what
keeps him horizontal long past his own alarm.
"""

import os
from pathlib import Path

# Revision: "through the wall" sells the misassignment in four words;
# end on the judging, the smug half-asleep activity itself.
LINE = (
    "I thought it was my neighbour's alarm through the wall, so I "
    "lay there judging them for not getting up."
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

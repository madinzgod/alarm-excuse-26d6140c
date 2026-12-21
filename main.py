#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v7: he did not ignore it, he processed it. Turning the alarm
off was meant to buy thinking time, but the half-asleep brain
treated the decision like a browser tab: closed it, wiped the
history so there was no evidence, and went back to sleep.
"""

import os
from pathlib import Path

# Revision: three beats, each more final — closed the tab is the
# decision, deleted the history is the cover-up, sleep is the crime.
LINE = (
    "I turned it off to think, and my brain closed the tab, "
    "deleted the history, and went back to sleep."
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

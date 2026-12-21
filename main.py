#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v3: an action beats a misidentification. He applauds the alarm
like a theatre audience, then invents an etiquette rule — leaving
before the encore is rude — to justify staying in bed. The manners
are the joke, and they sound genuinely half-asleep.
"""

import os
from pathlib import Path

# Revision: open on the applause itself, no throat-clearing, and end
# on "rude" so the invented etiquette is the last word.
LINE = (
    "I applauded. Half asleep, I thought the alarm was the end of a "
    "show, and leaving before the encore felt rude."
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

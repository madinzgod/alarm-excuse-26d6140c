#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v4: a bodily detail everyone recognises — one eye open, one
still dark — reframed as a software bug. Waiting for the update in
bed turns doing nothing into a support ticket he has already filed,
which is fresher than theatre manners and very mutterable.
"""

import os
from pathlib import Path

# Revision: "filed it" does the bureaucratic work in two words, so
# the line can end on the bed — where he stayed the whole time.
LINE = (
    "One eye opened, the other stayed dark, so I filed it as a "
    "software bug and waited for the update in bed."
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

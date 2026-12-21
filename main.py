#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Angle v2: stronger than dream-me because the mistake is concrete and
domestic — a beeping box misidentified in the dark. He does not deny
hearing it; he politely waits for food he never cooked, which makes
the lie sound half-asleep and oddly courteous.
"""

import os
from pathlib import Path

# Revision: "waited politely" is the laugh — courtesy toward an
# appliance — so it gets the final slot, nothing after it.
LINE = (
    "I heard it. I just thought it was the microwave finishing "
    "something I never put in, so I waited politely."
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

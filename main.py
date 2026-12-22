#!/usr/bin/env python3
"""Write a houseplant's performance review of its owner to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Rating: 2/5. Strengths: bought a cute pot. Weaknesses: waters me after "
    "Googling 'monstera dying', gives me ring-light not sunlight, calls "
    "yellow leaves 'autumn vibes.' PIP advised."
)


def main() -> None:
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"Entry must be 1-200 characters, got {len(entry)}")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()

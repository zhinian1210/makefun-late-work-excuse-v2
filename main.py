#!/usr/bin/env python3
"""Write one funny excuse for being late to work to entry.txt."""

import os
from pathlib import Path


LINE = (
    "My alarm clock filed for annual leave, "
    "and my phone covered its shift by dying."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

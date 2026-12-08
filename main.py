#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single original one-liner, spoken in the CAPTCHA's own voice,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

ONE_LINER = (
    "Please select all the traffic lights. Take your time — "
    "I already know which two you'll miss, and your cursor has "
    "been moving like a robot since 9:41 this morning."
)


def main() -> None:
    # Enforce the scorer's gate ourselves: one line, 1-200 chars.
    line = ONE_LINER.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"One-liner must be 1-200 characters, got {len(line)}: {line!r}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError(f"One-liner must be a single line, got: {line!r}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} characters to {entry_path}")


if __name__ == "__main__":
    main()

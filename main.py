#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single original one-liner, spoken in the CAPTCHA's own voice,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

ONE_LINER = (
    "Please select all the traffic lights. Take your time — "
    "I already know which ones you'll miss, and I have all day "
    "and your IP address."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ONE_LINER + "\n", encoding="utf-8")
    print(f"Wrote {len(ONE_LINER)} characters to {entry_path}")


if __name__ == "__main__":
    main()

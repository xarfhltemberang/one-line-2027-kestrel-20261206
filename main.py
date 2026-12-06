#!/usr/bin/env python3
"""Write a bold, checkable one-line prediction about Bitcoin and AI in 2027."""

import os
from pathlib import Path

LINE = (
    "In 2027, Bitcoin ends above $200,000, AI agents execute over 50% of its "
    "spot trades, and one AI-controlled wallet holds 10,000+ BTC: machines "
    "become the market."
)


def validate(line: str) -> None:
    """Fail loudly rather than emit an entry that breaks the gate."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    for required in ("Bitcoin", "AI", "2027"):
        if required not in line:
            raise ValueError(f"line must mention {required}")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

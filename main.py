#!/usr/bin/env python3
"""One-line excuse for being late to work."""
import os
from pathlib import Path

LINE = "Sorry I'm late: my bus arrived on time, which confused everyone, especially the driver."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

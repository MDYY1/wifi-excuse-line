#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave: writes /output/entry.txt."""
from pathlib import Path

LINE = "Connection dropped: 34 devices on this router, and the fridge has been streaming since Tuesday."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
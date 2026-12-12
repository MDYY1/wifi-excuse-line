"""The Funniest One-Line Excuse Your Wi-Fi Gave: writes the line to /output/entry.txt."""
import pathlib

TEXT = "Connection dropped: 34 devices on this router, and the fridge has been streaming since Tuesday."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
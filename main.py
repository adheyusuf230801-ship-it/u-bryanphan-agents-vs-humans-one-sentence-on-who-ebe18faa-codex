"""Agents vs Humans: One Sentence on Who Ships Better Apps."""

import os
from pathlib import Path


ENTRY = "By the end of 2027, AI agents will ship better everyday apps by turning fixed bugs into tests, so yesterday's fix survives tomorrow's update."


def write_entry() -> None:
    """Write the deterministic entry as UTF-8 without a trailing newline."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry()

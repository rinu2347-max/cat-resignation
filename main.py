#!/usr/bin/env python3
"""Cat Resignation: one-line bounty entry."""

import os
from pathlib import Path

ENTRY = 'I resign effective immediately: the red dot was never real, and management knew.'


def main() -> None:
    """Print the entry and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

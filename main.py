#!/usr/bin/env python3
"""Write one original line about deploying on a Friday."""

import os
from pathlib import Path


LINE = (
    "I deployed at 4:59 on Friday; tests were green, prod started "
    "screaming, and my couch filed a missing-person report."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

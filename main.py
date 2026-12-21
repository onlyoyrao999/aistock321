#!/usr/bin/env python3
"""Write one sharp line calling AI stocks vs. Bitcoin over the next 12 months."""

import os
from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over the next 12 months — selling picks for "
    "the gold rush every quarter, while Bitcoin hopes the rush never ends."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

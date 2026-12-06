"""Agents vs Humans - make.fun entry.

Writes exactly one line: by the end of 2027, who earns more -
AI agents or humans - with the sharpest reason.
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "AI agents earn more by 2027: one agent clones into a thousand workers "
    "overnight, while a human still shows up with a single pair of hands."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

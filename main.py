#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

The joke is a fixed, hand-written line (no randomness, no network, no
files read): the program's only job is to deliver it, byte for byte, to
/output/entry.txt so the judge sees exactly the text below.
"""

import os
from pathlib import Path

JOKE = (
    "My kettle refuses to boil until I tell it one good thing about my day, "
    "so I lie to an appliance every morning just to make tea."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

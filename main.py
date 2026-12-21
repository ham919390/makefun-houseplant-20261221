#!/usr/bin/env python3
"""Write one given-up houseplant line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

# Revised: resignation-letter voice, ends on the plastic-plant punchline.
LINE = (
    "Tell the sun I said thanks, but I've retired. One brown leaf at a "
    "time, I'm handing in my notice — go water the plastic one."
)

LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

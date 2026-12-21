#!/usr/bin/env python3
"""A houseplant hands in its notice, one brown leaf at a time."""

import os

# Retired from the windowsill. The watering schedule was a rumor;
# the plastic plant can take the shift from here.
NOTICE = (
    "Tell the sun I said thanks, but I've retired. One brown leaf "
    "at a time, I'm handing in my notice — go water the plastic one."
)

MAX_CHARS = 160


def main() -> None:
    if len(NOTICE) > MAX_CHARS:
        raise ValueError(f"notice is {len(NOTICE)} chars, limit {MAX_CHARS}")
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(NOTICE + "\n")


if __name__ == "__main__":
    main()

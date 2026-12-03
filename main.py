#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line -- the day the world ends, with a short funny
reason -- to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no network,
no clock, no randomness: two runs produce byte-identical output.
"""

import os

ENTRY = "January 19, 2038, 03:14:07 UTC: the 32-bit clock overflows and time itself blue-screens."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

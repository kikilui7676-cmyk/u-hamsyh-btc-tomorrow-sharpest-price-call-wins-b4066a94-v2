#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Emits one committed two-sentence price call for Bitcoin tomorrow:
the expected move, the single key catalyst, and an exact invalidation
level. The call is written to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

CALL = (
    "Bitcoin reclaims $50,000 tomorrow as the quantum-encryption panic "
    "that crashed it to $40,800 unwinds and buyers chase the breakout "
    "through the $48,767 double ceiling. The call is dead on a daily "
    "close below $45,850."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

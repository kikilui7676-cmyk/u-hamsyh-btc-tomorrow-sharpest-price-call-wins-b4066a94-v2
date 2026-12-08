#!/usr/bin/env python3
"""BTC tomorrow: sharpest price call wins.

Writes a single two-sentence BTC call for 9 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Call (researched 8 Dec 2026, ~02:45 UTC): BTC ~$47,400 after rebounding
~18% off the $40,864 weekend low (5-6 Dec, lowest since Jan 2024).
7 Dec range: $45,868-$48,767, close ~$47,200. Tomorrow's catalyst is the
FOMC decision (14:00 ET, 9 Dec): a 25bp cut is 99% priced (Kalshi), so the
cut itself is no surprise -- the call is that it confirms the turn after
the leverage flush and keeps trapped shorts covering into $50,000.
Invalidation is the 7 Dec low: a daily close under it kills the thesis.
"""

import os
import sys

CALL = (
    "Bitcoin breaks and holds above $48,767, the 7 December high, and closes "
    "9 December above $50,000 as the Fed's 25bp cut at 14:00 ET tomorrow "
    "(99% priced) confirms the turn after the weekend flush to $40,864 and "
    "trapped shorts keep covering. "
    "The call is dead on a daily close below $45,868, the 7 December low."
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
    print(f"wrote {path} ({len(CALL)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

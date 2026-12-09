#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single exact SOL/USD price call for December 10, 2026, plus the
single catalyst behind it, to entry.txt.

Call (151 chars): SOL closes December 10 at $59.80, giving back a quarter
of its short-covering bounce as a fully-priced 25bp Fed hike meets a sticky
November CPI print.

Reasoning: SOL bounced +6.79% in 24h to ~$62.74 on short covering, but is
still -13.11% over 7 days. The 25bp FOMC hike is already ~99% priced in,
so it offers no fresh fuel, while a sticky November CPI print kills the
relief bid and hands a quarter of the bounce back.
"""

import os

CALL = (
    "SOL closes December 10 at $59.80, giving back a quarter of its "
    "short-covering bounce as a fully-priced 25bp Fed hike meets a "
    "sticky November CPI print."
)


def main() -> None:
    # The sealed scorer only counts entries of 1-160 characters as valid.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, gate max is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()

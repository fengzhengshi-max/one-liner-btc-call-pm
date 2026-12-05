#!/usr/bin/env python3
"""one-liner-btc-call-pm: entry program for make.fun's Rapid BTC Call Sprint.

Writes one committed Bitcoin price call to /output/entry.txt.
Deterministic, no network, no input files: the call below is part of
this program, written after checking the live market on 2026-12-05:
BTC broke below $46,000 and was trading near $44,900, down about
13% on the day after touching $42,000, on roughly $100B of volume.
"""

from pathlib import Path

ENTRY = (
    "Bearish: BTC breaks $42,000 by Dec 6, then tests $38,000 by Dec 9 "
    "-- the $46,000 floor failed on $100B of panic volume and no bid "
    "sits below until $40,000."
)

# The sealed gate accepts 1 to 160 characters of UTF-8 text.
MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}"
    )
    assert "\n" not in text, "the call must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

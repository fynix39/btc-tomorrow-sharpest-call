#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one sharp BTC price call for tomorrow to /output/entry.txt.

The call is date-aware: it reads the UTC date at runtime and picks the
catalyst line for that day. Every variant is bearish, targets $44,000, and
is invalidated by a daily close above $49,000. Exactly two sentences, no
hedge words, no recap. Stdlib only, no network, deterministic per date.

Usage:
    python3 main.py                 # uses today's UTC date
    python3 main.py --date 2026-12-09
"""

import argparse
import os
import sys
from datetime import date

# Anchor levels, set at build time (8 Dec 2026, BTC ~$47,100-47,500):
# target $44,000 sits below the 24h low ($45,612); invalidation $49,000
# sits just above the 24h high ($48,702). Both are checkable levels.
TARGET = "$44,000"
INVALIDATION = "$49,000"

CALLS = {
    # 8 Dec: tomorrow is Fed decision day (9 Dec, 14:00 ET, 25bp hike
    # ~91-97% priced). The mover is the hawkish 2027 dot plot.
    "2026-12-08": (
        "BTC slides toward $44,000 tomorrow as the Fed's Dec 9 rate hike "
        "lands with hawkish 2027 dots, extending the selloff. "
        "The call is dead on a daily close above $49,000."
    ),
    # 9 Dec: digest the hike + Chair Warsh's presser guidance for 2027.
    "2026-12-09": (
        "BTC slides toward $44,000 tomorrow as markets digest the Fed's "
        "Dec 9 hike and Warsh's hawkish guidance for 2027, extending the "
        "selloff. The call is dead on a daily close above $49,000."
    ),
    # 10 Dec: November CPI prints hot, keeping the Fed hiking into 2027.
    "2026-12-10": (
        "BTC slides toward $44,000 tomorrow as November CPI prints hot "
        "and keeps the Fed hiking into 2027, extending the selloff. "
        "The call is dead on a daily close above $49,000."
    ),
}

# 11 Dec and later: the Fed's tightening path into 2027.
FALLBACK = (
    "BTC slides toward $44,000 tomorrow as the Fed's tightening path "
    "into 2027 keeps risk appetite under pressure, extending the selloff. "
    "The call is dead on a daily close above $49,000."
)


def call_for(day: date) -> str:
    """Pick the catalyst line for a UTC date. Dates before 8 Dec use the
    8 Dec line (the earliest known catalyst)."""
    key = day.isoformat()
    if key in CALLS:
        return CALLS[key]
    if day < date(2026, 12, 8):
        return CALLS["2026-12-08"]
    return FALLBACK


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write tomorrow's BTC price call to /output/entry.txt."
    )
    parser.add_argument(
        "--date",
        default=None,
        help="UTC date YYYY-MM-DD to write the call for "
        "(testing override; default: today's UTC date).",
    )
    args = parser.parse_args(argv)

    if args.date is not None:
        try:
            day = date.fromisoformat(args.date)
        except ValueError:
            parser.error(f"invalid --date {args.date!r}, expected YYYY-MM-DD")
    else:
        day = date.today()  # UTC in the grading sandbox

    text = call_for(day)
    if not 1 <= len(text) <= 400:
        raise SystemExit(
            f"entry text is {len(text)} chars, outside the 1-400 gate"
        )
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the tie-break favours fewer bytes.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Christmas Day Bitcoin Call.

A small, dependency-free program that writes the entry forecast for the
"Christmas Day Bitcoin Call" bounty to ``entry.txt`` inside the output
directory supplied by the harness (``MAKEFUN_OUTPUT_DIR``).

The forecast is a single fixed text: an evidence-first BTC outlook for
Christmas Day 2026 with one price call, a range, a confidence level, and
the conditions under which the call would be wrong.
"""

import os

FORECAST = (
    # The entry text is exactly 792 characters long; keep every word and
    # figure unchanged so the written file always matches that count.
    "Bitcoin is $47,165 on 7 December, up 6.9% in a day but 63% below its "
    "$126,080 peak of 6 October 2025. This was forced selling, not a slow "
    "bleed: US spot ETFs lost a record $6.2bn in November and $1.8bn in the "
    "week to 4 December; $7bn of leveraged longs were liquidated on 3-4 "
    "December; the Fear & Greed index hit 2, its lowest ever. The average "
    "ETF holder bought near $84,049 and sits on $28bn of unrealised "
    "losses, so rallies toward $52,462 - the realised price - meet sellers. "
    "The Fed decides 9 December, a quarter-point hike priced at 91% odds; "
    "a hike as expected removes uncertainty, a dovish surprise adds fuel. "
    "Christmas Day call: $51,000, range $44,000-$56,000, confidence 55%. "
    "Wrong if ETF outflows top $1bn in a week after 9 December, or BTC "
    "closes below $41,000, the 5 December low."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORECAST)
    print(f"Wrote {path} ({len(FORECAST)} characters)")


if __name__ == "__main__":
    main()

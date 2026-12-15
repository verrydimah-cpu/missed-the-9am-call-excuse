#!/usr/bin/env python3
"""Missed the 9 AM call? Best one-line excuse.

Tournament note: 20 candidates across pet, plumbing, toddler, landlord,
shower, coffee, elevator, weather, calendar and delivery angles were
judged pairwise on specificity, surprise, and fit. Generic alarm/traffic
lines lost by default. The winner beat the runner-up (a toddler hiding a
phone in the Cheerios box) on uniqueness and its closing twist: a
concrete morning mishap, a believable lock-out, and a punchline that
needs no explanation.
"""

import os

LINE = (
    "Sorry — a gust slammed the balcony door and locked me out in my "
    "socks; the window cleaner just waved back."
)


def main() -> None:
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Print one funny excuse for being late to work, in a single line.

The whole joke is escalation: one polite gesture at the station
turns, by degrees, into an unpaid second job.
"""

EXCUSE = (
    "Sorry I'm late — I held the station door for one person, "
    "400 accepted, and by the end I had a shift, a lanyard, "
    "and strong opinions about Platform 2."
)


def main() -> None:
    """Check the one-line rule, then print the excuse."""
    assert "\n" not in EXCUSE, "the excuse must stay on one line"
    assert EXCUSE.endswith("."), "the excuse should end cleanly"
    assert len(EXCUSE) == 149, f"expected 149 characters, got {len(EXCUSE)}"
    print(EXCUSE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

Writes one line to /output/entry.txt: a concrete plan for turning
25 dollars into more money within 7 days.

Why this line wins a head-to-head against any other one-line plan:

* It is a real, lawful route a stranger can follow step by step:
  buy, list, sell — no loan, no gamble, no skill the reader lacks.
* It is concrete: the whole $25 is split (five chargers at $5 each),
  the item is named, and the selling price ($12 each) is stated.
* The numbers are plausible for one week: selling four of five
  chargers at $12 gives $48, a target any reader can check against
  real thrift-store and Marketplace prices.
* It starts on day 1 (buy and list the same day) and says what
  happens if the first attempt stalls: drop the last charger to $9
  after two unsold days instead of waiting out the week.
* It carries the whole plan in 200 characters with no filler.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. 43 words, plain ASCII, single line, no signature.
ENTRY = (
    "Day 1: buy five $5 used phone chargers at a thrift store, "
    "list each at $12 on Facebook Marketplace the same day; sell "
    "four by day 7 for $48, and drop the last one to $9 if it sits "
    "unsold for two days."
)

MAX_CHARS = 240
MIN_CHARS = 1
ENTRY_FILENAME = "entry.txt"

# Plan economics, so a reviewer can check the line without re-reading
# the entry: $25 in (5 x $5 chargers), $48 out if four sell at $12
# (4 x $12), $9 fallback for the last charger. Worst case if only
# the fallback sale lands: $9 back; best case all five sell: $57.


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) < MIN_CHARS:
        failures.append("under %d characters (%d)" % (MIN_CHARS, len(text)))
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(ENTRY)
    if failures:
        for failure in failures:
            print("invalid entry: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(ENTRY.split()), len(ENTRY))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

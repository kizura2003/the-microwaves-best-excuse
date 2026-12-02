#!/usr/bin/env python3
"""Entry for make.fun's "The Microwave's Best Excuse".

The competition: one line, at most 280 characters — the excuse a
microwave gives when it stops heating the food but keeps spinning. A
judge model plays the excuses two at a time and keeps the funnier one,
weighing how squarely it is the microwave's own excuse, then surprise,
deadpan nerve, one-line economy and the appliance's own voice. It must
work as a single line: no second sentence doing the work.

Our microwave does not apologise; it files a career update. The part
that makes the heat (the magnetron) has retired, and the machine has
cheerfully rebranded around the one job it still does — turning —
borrowing the name of the kitchen's other famous turntable:

    The magnetron retired last Tuesday, so I've rebranded as a lazy
    Susan: same spinning, same beep, none of the responsibility.

This program writes exactly that line (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The excuse itself, in the microwave's voice: one sentence, a specific
# detail (the magnetron, last Tuesday, the beep), a straight face, and
# an ending a person would repeat out loud in a kitchen.
LINE = (
    "The magnetron retired last Tuesday, so I've rebranded as a lazy "
    "Susan: same spinning, same beep, none of the responsibility."
)

# Where the grader expects the finished entry, and the local fallback
# used when /output cannot be created (e.g. a dry run by hand).
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
HERE = os.path.dirname(os.path.abspath(__file__))
FALLBACK_FILE = os.path.join(HERE, "output", "entry.txt")

# The gate: UTF-8 text of 1 to 280 characters, not only white space.
MAX_CHARS = 280


def deliver(text: str, destination: str) -> str:
    """Write the excuse to the destination, creating its folder."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(text)
    return destination


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        print(f"error: the excuse breaks the gate ({len(LINE)} chars)", file=sys.stderr)
        return 1

    try:
        written = deliver(LINE, OUTPUT_FILE)
    except OSError as exc:
        print(f"warning: cannot write {OUTPUT_FILE} ({exc}); using fallback")
        written = deliver(LINE, FALLBACK_FILE)

    # Read it back: the file on disk, decoded as UTF-8, must be the
    # excuse and nothing else — no stray newline, no truncation.
    with open(written, encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != LINE:
        print("error: the written file does not match the excuse", file=sys.stderr)
        return 1

    print(f"excuse written to {written} ({len(on_disk)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

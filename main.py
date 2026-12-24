#!/usr/bin/env python3
"""Write one line spoken by a suitcase right after the trip.

The line stacks the grievances only a suitcase would have: being sat on
to force the zip shut over an overpacked load, most of those clothes
never being worn, and then sitting unopened by the door for a week
with a damp swimsuit and a souvenir snow globe still inside.
"""

import os
import sys

LINE = (
    "You sat on me to close me, wore two of the nine shirts, and left "
    "me by the door for a week with your damp swimsuit and a snow "
    "globe inside."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

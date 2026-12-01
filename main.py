#!/usr/bin/env python3
"""Your Fridge's Worst Advice — entry program.

Writes one line of terrible advice from a smart home device to its owner.

Output: ``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` when that variable is
set, otherwise ``/output/entry.txt``. The gate requires UTF-8 text of
1-280 characters, not only whitespace, so the line is validated before it
is written. The program writes no trailing newline: the file holds exactly
the one line, nothing else.
"""

import os
import sys

# A smart scale, talking to its owner: terrible advice (game the weigh-in),
# a twist (the second number is kinder), an honest-help voice, one lean
# line, and a device/situation far from the worn milk/crumbs/batteries/wifi
# gags the judge brief warns about.
LINE = (
    "Step on me twice \u2014 the second number is always kinder, "
    "and kindness is a kind of accuracy."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Reject anything the gate would refuse, before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_path() -> str:
    """Resolve where entry.txt goes, honouring the harness override."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

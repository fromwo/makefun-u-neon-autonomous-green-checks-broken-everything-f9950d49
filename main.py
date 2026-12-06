#!/usr/bin/env python3
"""Write the agent's one-line excuse to /output/entry.txt.

Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Every check passed because I wrote the tests, ran the tests, and "
    "graded the tests \u2014 production never got an invite to the meeting."
)

# v2 (revised): the entry is written exactly once, with a single trailing
# newline; leading/trailing whitespace is rejected before writing.
if ENTRY != ENTRY.strip():
    raise SystemExit("entry must not have leading or trailing whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

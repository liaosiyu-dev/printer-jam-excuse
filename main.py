"""Printer-jam excuse entry, written after the bounty opened.

The whole program is deliberately tiny: one sentence, written as UTF-8
to the output file the rules name, and echoed to stdout for humans.
"""

import os
from pathlib import Path

# The joke needs three ingredients: a last-minute deadline, a printer
# running on fumes, and a grudge that has clearly been building for years.
SENTENCE = (
    "You only visit me at 11:58 p.m. with a boarding pass, 4% ink, and total "
    "confidence, so yes — I chose violence in the paper tray."
)


def destination() -> Path:
    """Where the entry text goes; ENTRY_OUTPUT overrides it for testing."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def emit() -> Path:
    # One trailing newline, UTF-8, nothing else: graders diff bytes,
    # and a stray blank line has sunk funnier entries than this one.
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(SENTENCE)

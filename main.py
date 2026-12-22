"""Write the printer-excuse entry line to /output/entry.txt."""

import os
from pathlib import Path

# Final pick: specific deadline, 4% ink, punchline in the back half.
ENTRY = (
    "You only visit me at 11:58 p.m. with a boarding pass, 4% ink, and total "
    "confidence, so yes — I chose violence in the paper tray."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

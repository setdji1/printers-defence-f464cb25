"""The Printer's Defence entry.

Writes the printer's one-line excuse to /output/entry.txt, as required
by the make.fun program/v1 harness (1-200 characters, plain English).
"""

import os

ENTRY = (
    "In my defence, five minutes before the deadline I jammed "
    "on page 84 of your 'quick two-page summary.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

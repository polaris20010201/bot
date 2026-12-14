#!/usr/bin/env python3
"""Write the contest's single-line Bitcoin price call."""

from pathlib import Path

ENTRY = (
    "Bitcoin at $46,800 USD Friday, Dec 18: U.S. spot BTC ETFs are down "
    "$804M net in December through Dec 11, keeping flow demand fragile."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

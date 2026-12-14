#!/usr/bin/env python3
"""Write the contest's single-line Bitcoin price call."""

from pathlib import Path

PRICE_USD = 46_800
TARGET_DATE = "Friday, Dec 18, 2026"
FLOW_REASON = (
    "U.S. spot BTC ETFs are down $804M net in December through Dec 11, "
    "keeping spot demand fragile."
)
ENTRY = f"Bitcoin at ${PRICE_USD:,} USD on {TARGET_DATE}: {FLOW_REASON}"


def render_entry() -> str:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must contain 1 to 160 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

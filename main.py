"""The Printer Excuse Open.

One line: the funniest excuse for why the printer never works exactly
when you need it most. It can print — it just chooses not to, out of
professional respect for your panic.
"""

import os

EXCUSE = (
    "The printer saw your 9 a.m. deadline, printed one perfect page only "
    "to prove it could, then jammed on page two out of professional "
    "respect for your panic."
)


def build_excuse() -> str:
    """Return the excuse, checking it fits the gate (1-160 chars)."""
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"excuse must be 1-160 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_excuse()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()

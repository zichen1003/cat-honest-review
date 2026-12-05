#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line — the honest review a cat would give its human —
to /output/entry.txt. The line must be 1-120 characters, UTF-8, one line.
"""

import os

LINE = (
    "Four stars: warm laptop, decent lap — but he locks the bedroom "
    "door at 3 a.m., peak zoomies, and calls it 'sleeping'."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

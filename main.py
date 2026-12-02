#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single sales line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Standard library only; no network.
"""

import os

ENTRY = (
    "SPF 5000: one dab and daylight is just weather — "
    "brunch at noon, beach at midday, and a sunrise that's "
    "finally a view, not a verdict. Buy the bottle, keep the centuries."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

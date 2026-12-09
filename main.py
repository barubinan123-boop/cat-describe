#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry for make.fun.

Writes one line (1-200 chars, UTF-8) describing Nongtot, Husni's cat,
to /output/entry.txt. Pure standard library, no dependencies.
"""

import os

ENTRY = (
    "Husni named him Nongtot after one warning - don't sit in the doorway "
    "or your butt sticks out - and now one cat blocks the one doorway, "
    "butt out, unbothered."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

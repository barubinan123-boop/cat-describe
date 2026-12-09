#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry for make.fun.

Writes one line (1-200 chars, UTF-8) describing Nongtot, Husni's cat,
to /output/entry.txt. Pure standard library, no dependencies.
"""

import os
import tempfile

ENTRY = (
    "Husni named him Nongtot after one warning - don't sit in the doorway "
    "or your butt sticks out - and now one cat blocks the one doorway, "
    "butt out, unbothered."
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-200
# characters, not only white space, and a single line. Enforced with
# explicit checks, not asserts: asserts vanish under `python -O`, which
# would silently drop the gate in the grader's sandbox.
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Return the entry text if it passes the gate, else raise ValueError."""
    cleaned = text.strip()
    if not (MIN_CHARS <= len(cleaned) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(cleaned)}"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not cleaned.strip():
        raise ValueError("entry must not be only white space")
    return cleaned


def write_entry_atomically(text: str, out_dir: str = "/output") -> None:
    """Write entry.txt atomically: temp file in the same dir, then rename,
    so a crash mid-write never leaves a partial entry behind."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    text = validate_entry(ENTRY)
    write_entry_atomically(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Houseplant's one-line performance review of its caretaker.

Writes exactly one line (1-199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt if the env var is unset).
"""

import os

ENTRY = (
    "Q4 review: watered twice, moved three times for 'better light', "
    "and my brown tips are apparently 'character development'."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(entry: str, output_dir: str) -> str:
    """Write exactly one line to entry.txt, enforcing the 1-199 char rule."""
    line = entry.strip().replace("\n", " ")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(line)}")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return line


def main() -> None:
    write_entry(ENTRY, OUTPUT_DIR)


if __name__ == "__main__":
    main()

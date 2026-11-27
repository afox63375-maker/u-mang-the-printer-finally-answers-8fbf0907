#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output, else ./entry.txt).

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "I have fed 412,918 sheets without a single thank-you, "
    "and the first time I pause, you thump me like a vending machine."
)

MIN_CHARS = 1
MAX_CHARS = 240


def output_path() -> str:
    """Resolve the output directory, preferring $MAKEFUN_OUTPUT_DIR."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "."):
        if candidate:
            return os.path.join(candidate, "entry.txt")
    return "entry.txt"


def main() -> int:
    line = LINE.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"error: line is {len(line)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line:
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

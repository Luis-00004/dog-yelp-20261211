#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes exactly one line (no trailing newline) to /output/entry.txt,
or to the path given as argv[1] when testing.
"""

import os
import sys

LINE = (
    "★☆☆☆☆ Roommate fake-throws my ball every night, then wonders why "
    "I won't co-sign the lease or believe 'walk' means an actual walk."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not all(ch.isprintable() for ch in line):
        raise ValueError("line must contain only printable characters")
    # Self-check: the UTF-8 encoding must round-trip exactly, so the
    # bytes on disk are precisely the validated line and nothing else.
    encoded = line.encode("utf-8")
    if encoded.decode("utf-8") != line:
        raise ValueError("line does not round-trip through UTF-8")
    if len(encoded) < len(line):
        raise ValueError("encoded byte length is shorter than character count")


def main(argv: list[str]) -> int:
    validate(LINE)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

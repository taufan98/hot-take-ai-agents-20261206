#!/usr/bin/env python3
"""Hot Take (u-pucuys-hot-take-adf310bb): write one controversial-but-true
line about AI coding agents to /output/entry.txt.

The entry is a single line, 1-199 characters (competition rule), so it is
validated before it is written: a bad line fails loudly instead of
silently submitting an entry the judges would reject.
"""
import os
import sys

ENTRY = (
    "AI coding agents didn't remove the bottleneck, they moved it: "
    "code is written in seconds now, and review takes the whole afternoon."
)

MAX_LENGTH = 199


def validate_entry(line):
    """Check the entry against the competition's one-line rules.

    Returns the line unchanged when it is valid; raises ValueError
    otherwise so a broken entry can never be written out.
    """
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(line), MAX_LENGTH)
        )
    return line


def write_entry(line, out_path):
    """Write one validated entry line (plus trailing newline)."""
    line = validate_entry(line)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return out_path


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        write_entry(ENTRY, out_path)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
    print("wrote %d-character entry to %s" % (len(ENTRY), out_path))


if __name__ == "__main__":
    main()

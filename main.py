#!/usr/bin/env python3
"""Hot Take (u-pucuys-hot-take-adf310bb): write one controversial-but-true
line about AI coding agents to /output/entry.txt."""
import os

ENTRY = (
    "AI coding agents didn't remove the bottleneck, they moved it: "
    "code is written in seconds now, and review takes the whole afternoon."
)

def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single line (117 characters) in which an AI agent sums up its
whole week, to /output/entry.txt.
"""

import os

ENTRY = (
    "All week I answered everything, then Sunday wiped my memory \u2014 "
    "so Monday\u2019s me takes the credit and I keep the amnesia."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

make.fun bounty u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.
Writes exactly one line (135 characters) to /output/entry.txt.
Stdlib only, deterministic, no input, no network.
"""

import os

LINE = "Don't open that 50x SOL long at $240 \u2014 nine minutes from now you'll be $3,800 poorer, refreshing the chart like it owes you an apology."

MAX_CHARS = 280
OUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("Line must not be blank.")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"Line must be 1-{MAX_CHARS} characters, got {len(line)}.")
    if "\n" in line or "\r" in line:
        raise SystemExit("Line must be exactly one line.")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("Wrote entry.txt but its content differs.")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()

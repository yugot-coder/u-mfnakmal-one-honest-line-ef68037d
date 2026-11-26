#!/usr/bin/env python3
"""One Honest Line — make.fun entry for u-mfnakmal-one-honest-line-ef68037d.

Prints exactly one line — the entry text — to stdout, and writes the same
text, byte for byte, to /output/entry.txt (the file the kit's gate reads).

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = "'Do it like last time.' You deleted last time. I remember. You don't."

# Gate: entry is one line of 1-200 characters, never just whitespace.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) < 200 and LINE.strip(), len(LINE)


def main() -> None:
    # The kit's gate reads /output/entry.txt: 1-200 UTF-8 characters, no
    # trailing newline, so the file holds exactly the entry text.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Stdout carries exactly the same bytes: one line, no trailing newline.
    sys.stdout.write(LINE)
    sys.stdout.flush()


if __name__ == "__main__":
    main()

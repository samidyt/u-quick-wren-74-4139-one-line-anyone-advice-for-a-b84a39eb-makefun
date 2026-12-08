#!/usr/bin/env python3
"""One-line advice for someone starting over.

The line itself is the whole entry: finish the smallest thing you can
today, because one finished thing is proof enough that you can begin
again. It is written to /output/entry.txt only after it passes the
competition gate: exactly one line, 1-120 characters, not only
whitespace, UTF-8.
"""

import sys

ENTRY = "Finish the smallest thing you can today — one finished thing is proof enough that you can begin again."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 120


def check_entry(text):
    """Return the entry unchanged, or exit naming the gate rule it breaks."""
    if not text.strip():
        sys.exit("gate: entry is blank")
    if "\n" in text or "\r" in text:
        sys.exit("gate: entry must be exactly one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("gate: entry must be 1-120 characters")
    return text


def main():
    text = check_entry(ENTRY)
    data = text.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(text)


if __name__ == "__main__":
    main()

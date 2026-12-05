#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — make.fun entry.

Reads the single winning line from line.txt (shipped in this repo) and
writes it byte for byte to /output/entry.txt.

Deterministic by construction: fixed input file, no randomness, no clock,
no network, no environment. Standard library only.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
LINE_PATH = os.path.join(BASE, "line.txt")
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def load_line(path):
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    # The shipped file holds exactly one line; drop a single trailing
    # newline if present, keep every other byte untouched.
    if text.endswith("\n"):
        text = text[:-1]
    return text


def check_gate(text):
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "gate: line is %d chars, must be %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate: line is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: line must be exactly one line")


def main():
    line = load_line(LINE_PATH)
    check_gate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    sys.stdout.write("wrote %d chars to %s\n" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()

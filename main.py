#!/usr/bin/env python3
"""Writes the honest restart-popup one-liner to /output/entry.txt.

Entry for make.fun's "Restart Required to Update: The Honest One-Line
Popup" bounty. Python 3 stdlib only, no network, no stdin, deterministic.
"""

import os

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 "
    "including the email you've rewritten six times \u2014 close in 10 "
    "seconds. [Restart Now] [Remind Me Later (same thing)]"
)


def check_entry(text):
    """Gate: the entry must be non-empty, not whitespace-only, <= 199 chars."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 199:
        raise ValueError("entry must be at most 199 characters, got %d" % len(text))


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

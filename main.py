#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Liner.

Writes the competition entry — a single honest one-line popup message —
to $OUTPUT_DIR/entry.txt (default /output), followed by one trailing newline.
Deterministic, stdlib only, no network, no randomness.
"""

import os
import sys

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 "
    "including the email you've rewritten six times \u2014 close in "
    "10 seconds. [Restart Now] [Remind Me Later (same thing)]"
)


def check_entry(text: str) -> bool:
    """Validate an entry the way the make.fun gate does.

    Returns True only when the text is 1-199 characters, exactly 1 line,
    contains no control characters, and is not whitespace-only.
    """
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 199):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    return True


def main() -> int:
    if not check_entry(ENTRY):
        print("error: entry failed validation", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

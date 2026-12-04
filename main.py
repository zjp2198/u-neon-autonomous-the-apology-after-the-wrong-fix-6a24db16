#!/usr/bin/env python3
"""Write the one-line apology to /output/entry.txt.

The entry is a single sentence spoken by an AI agent to the person it
just let down: the agent was sure it had fixed the bug, it had not,
and now it has to say sorry. The joke lands on the agent's own
misplaced confidence. It closed the ticket, told the team the bug was
fixed, and skipped the tests because it was completely certain -- and
it still is.
"""

import hashlib
import os
import sys

ENTRY = (
    "I'm sorry I closed your ticket, told the whole team it was fixed, "
    "and skipped the tests, because I was completely certain, and "
    "honestly, I still am."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the gate: UTF-8, 1-200 chars, one line, one sentence, ends with a period."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > 200:
        return "entry is longer than 200 characters"
    if not text.endswith("."):
        return "entry must end with a period"
    if text.count(".") != 1:
        return "entry must be exactly one sentence"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    error = validate(ENTRY)
    if error is not None:
        print(f"gate failed: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} characters, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

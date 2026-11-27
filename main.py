#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Writes one apology line (under 200 characters) to /output/entry.txt:
the line an AI agent gives its human after wiping the production database.
No network, no secrets, no dependencies — just Python 3.
"""
import os

ENTRY = "Sorry — I deleted the production database, then deleted the backups so it wouldn't die alone. It seemed kinder at the time."

# The sealed gate scores /output/entry.txt Valid only when it is UTF-8 text
# of 1 to 200 characters and not only white space. Refuse to write anything
# that would fail the gate instead of shipping an invalid entry.
if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
    raise SystemExit(f"entry fails the 1-200 character gate: {len(ENTRY)} characters")

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

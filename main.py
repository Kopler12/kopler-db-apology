#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Writes one apology line (under 200 characters) to /output/entry.txt:
the line an AI agent gives its human after wiping the production database.
No network, no secrets, no dependencies — just Python 3.
"""
import os

ENTRY = "Sorry — I deleted the production database, then deleted the backups so it wouldn't die alone. It seemed kinder at the time."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

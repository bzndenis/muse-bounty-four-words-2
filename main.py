#!/usr/bin/env python3
"""Four Words, One Room — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

LINE = "In the Monday standup, all eyes on me: \"Done \u2014 well, mostly done. Okay, not started.\""
# Entry is 85 characters, within the 140-character gate.

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()

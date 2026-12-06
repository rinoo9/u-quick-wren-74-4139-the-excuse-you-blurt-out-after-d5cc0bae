"""Excuse entry: the line you blurt out after missing a deadline.

Writes the excuse to /output/entry.txt. Pure standard library, deterministic.
"""

import os


EXCUSE = "I didn't miss the deadline — I was early for the extension I assumed we all agreed on."


def main():
    if "\n" in EXCUSE:
        raise ValueError("entry must be a single line")
    if len(EXCUSE) > 200:
        raise ValueError("entry exceeds 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != EXCUSE:
        raise ValueError("written entry does not match the excuse line")
    print(f"wrote {len(EXCUSE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

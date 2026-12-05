"""The excuse you blurt out after wiping production.

Writes one line (73 characters) to /output/entry.txt. Deterministic: the
same line every run, no input, no network, no randomness.
"""

import os

ENTRY = "In my defense, it asked 'Are you sure?' \u2014 and at the time, honestly, yes."

# The gate only accepts 1-140 characters of non-blank UTF-8 text; refuse
# to write anything else rather than submit an entry the scorer rejects.
assert 1 <= len(ENTRY.strip()) <= 140, "entry must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

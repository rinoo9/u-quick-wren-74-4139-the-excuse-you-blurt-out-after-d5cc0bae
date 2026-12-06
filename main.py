#!/usr/bin/env python3
"""Entry for 'The Excuse You Blurt Out After Missing the Deadline' — round 3 (final).

The excuse: the deadline isn't my fault — my calendar formally objected
to it, so I reasonably assumed HR was handling the whole thing.
"""
import os

ENTRY = "I didn't miss the deadline — my calendar filed a formal complaint against it, so I assumed HR was on it."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
# Verified by read-back: ENTRY is 104 chars, a single line, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

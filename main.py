#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — entry writer (v1).

Writes the single funniest one-line complaint from a refrigerator at 2 AM
to /output/entry.txt (no trailing newline).
"""

LINE = "I've kept the same pickles alive since March, and your 2 AM thanks is sighing at my light."

# Gate guards: 1-139 chars, single line, non-whitespace, no trailing newline.
assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} chars, must be 1-139"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert LINE.strip() == LINE and LINE.strip(), "line must be non-whitespace with no leading/trailing whitespace"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

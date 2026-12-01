"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the entry text to /output/entry.txt (1-180 chars, single line).
"""

import os

ENTRY = "Sorry I missed standup \u2014 my Roomba herded the cat onto my keyboard, and the cat is now presenting my update."

MAX_CHARS = 180


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()

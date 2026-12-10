#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes one line -- the sentence a mom has repeated ten thousand times,
word for word the way she says it -- to /output/entry.txt.

The line is a fictional, generic-but-specific mom catchphrase: invented
for this entry, not a quote from any real person.
"""

import os

LINE = (
    "This is not a hotel \u2014 shoes off at the door, coat on the hook, "
    "and if that door slams once more, you'll be sleeping "
    "out in the garden with the dog."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

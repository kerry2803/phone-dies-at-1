#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest (make.fun).

Writes a single one-line joke about the moment a phone dies at 1%
battery to /output/entry.txt. Gate: UTF-8, 1-140 characters.
"""

import os

ENTRY = (
    'At 1%, my phone typed "I love you" to Mum at 23:47, died mid-word, '
    "and she spent the whole night convinced autocorrect had kidnapped me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read back and verify the gate (UTF-8, 1-140 chars, not blank).
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 140, f"gate failed: {len(written)} chars"
    assert written.strip(), "entry is whitespace-only"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest Loading Screen Tip for Real Life.

Writes a single loading-screen tip (one sentence, at most 25 words)
to entry.txt inside MAKEFUN_OUTPUT_DIR, then reads it back and
verifies the gate: 1-160 characters and at most 25 words.
"""

import os

ENTRY = (
    "Tip: Write the date on leftovers; by day four, that label is just "
    "the tombstone for soup you will throw away unopened."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match the entry string"
    assert 1 <= len(written) <= 160, f"entry is {len(written)} characters"
    assert len(written.split()) <= 25, f"entry is {len(written.split())} words"
    assert "\n" not in written, "entry must be a single line"
    terminators = sum(written.count(mark) for mark in ".!?")
    assert terminators == 1 and written.endswith("."), "entry must be one sentence"
    print(f"Wrote {len(written)} characters, {len(written.split())} words to {entry_path}")


if __name__ == "__main__":
    main()

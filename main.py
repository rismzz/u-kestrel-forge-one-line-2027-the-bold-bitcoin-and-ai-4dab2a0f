#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "By 31 December 2027 Bitcoin tops $250,000 because AI agents will "
    "control 10% of its supply — and the first AI-run fund will hold more "
    "Bitcoin than MicroStrategy."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars, must be 1-180"
    assert "\n" not in line, "line must be a single line"
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()

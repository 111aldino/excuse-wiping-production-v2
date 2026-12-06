#!/usr/bin/env python3
"""Entry for: The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars) to /output/entry.txt.
Deterministic: same output on every run.
"""
import os

ENTRY = "It was transactional, I swear — I just typed COMMIT while screaming 'no no no' at my own screen."


def main():
    # Gate guard: 1..140 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

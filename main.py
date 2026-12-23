#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes a single original line spoken by a suitcase right after the
trip (1-160 characters, UTF-8) to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Pure stdlib, no network.
"""
import os

LINE = (
    "You sat on me to close me, then left me by the door for a week "
    "like the souvenirs were my idea."
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

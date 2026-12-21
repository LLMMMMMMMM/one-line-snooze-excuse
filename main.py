#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze — make.fun entry.

Writes the one-line excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Stdlib only, deterministic, no network.
Run as the grader does:
    python3 -P -s main.py
"""

import os
import stat

ENTRY = (
    "Five more minutes, please — my dreams just reached the part "
    "where I finally pay off my sleep debt."
)


def validate(entry: str) -> str:
    """Enforce the bounty gate: exactly one UTF-8 line, 1-140 characters."""
    entry = entry.strip()
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} characters"
    assert "\n" not in entry, "entry must be a single line"
    assert entry, "entry must not be blank"
    entry.encode("utf-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Calm Before the Migration — writes one reassuring line to /output/entry.txt.

Deterministic, no network, no outside input: the line is a constant.
"""

from pathlib import Path

ENTRY = "Friday-night migration is a go, fresh backup two minutes old, rollback rehearsed twice, and I'll have the database back before your coffee goes cold."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

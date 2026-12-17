#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: write one line (<=120 chars) to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Sweetie, I told Pastor Dale you pray every night; "
    "he put you on the 5 a.m. prayer chain, so now you have to."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if raw:
        return Path(raw)
    return Path("/output")


def validate(line: str) -> str:
    """Gate mirror: UTF-8 text, 1-120 characters, exactly one line."""
    if not (1 <= len(line) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

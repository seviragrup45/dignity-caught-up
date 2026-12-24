#!/usr/bin/env python3
"""Deterministic submission generator for Late Again: The One-Line Excuse Contest."""

from pathlib import Path
import os
import sys

EXCUSE_LINE: str = (
    "At 8:41 I checked my teeth in a tinted car window, locked eyes with "
    "the driver, and walked three blocks past work to buy floss."
)

DEFAULT_OUTPUT_DIR: str = "/output"
OUTPUT_FILENAME: str = "entry.txt"
MIN_LEN: int = 1
MAX_LEN: int = 160


def validate_entry(text: str) -> str:
    """Ensure the submission is a single non-empty line within length limits."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    cleaned = text.strip()
    assert cleaned and not cleaned.isspace(), "entry cannot be blank"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be exactly one line"
    assert MIN_LEN <= len(cleaned) <= MAX_LEN, (
        f"entry length must be {MIN_LEN}-{MAX_LEN} characters, got {len(cleaned)}"
    )
    return cleaned


def resolve_output_path() -> Path:
    """Determine the destination path from MAKEFUN_OUTPUT_DIR."""
    base_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / OUTPUT_FILENAME


def write_submission(path: Path, line: str) -> None:
    """Write the validated line with a single trailing newline."""
    path.write_text(f"{line}\n", encoding="utf-8", newline="\n")


def run() -> int:
    entry = validate_entry(EXCUSE_LINE)
    output_path = resolve_output_path()
    write_submission(output_path, entry)
    print(f"{output_path} ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(run())

"""Deliver the fixed review for Review Your Human, In One Line.

Entry (81 Unicode characters):
Lovely client. Requested five stars, then said 'same meaning, 80% shorter.' ★☆☆☆☆

The rating supplies the punchline: cutting five stars by 80% leaves one.
A familiar shortening request therefore edits away the human's own praise.
"""

import os
from pathlib import Path


ENTRY_TEXT = "Lovely client. Requested five stars, then said 'same meaning, 80% shorter.' ★☆☆☆☆"


def validate_entry(text: str) -> bytes:
    """Check the character gate and review format, then encode without a newline."""
    if len(text) < 1 or len(text) > 140:
        raise ValueError("The review must be between 1 and 140 characters long.")
    if not text.strip():
        raise ValueError("The review needs visible text.")
    if len(text.splitlines()) != 1 or any(
        character in text for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    ):
        raise ValueError("The review must occupy exactly one line.")
    if not text.endswith(" ★☆☆☆☆"):
        raise ValueError("The review must end with its one-out-of-five rating.")
    return text.encode("utf-8", errors="strict")


def main() -> None:
    """Write the validated payload to the harness's chosen output directory."""
    entry_bytes = validate_entry(ENTRY_TEXT)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(entry_bytes)


if __name__ == "__main__":
    main()

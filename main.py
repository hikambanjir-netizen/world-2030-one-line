#!/usr/bin/env python3
"""Write one funny, eerily plausible prediction about everyday life in 2030.

The line targets a specific ordinary scene — renewing a driver's license —
where digitisation makes the transaction instant while identity-proofing
gets slower. That contrast (nine seconds vs. three appointments and a
witness) is the joke and the eerie plausibility in one breath.
"""

import os
from pathlib import Path

LINE = (
    "In 2030, renewing your driver's license takes nine seconds; "
    "proving you renewed it takes three appointments and a witness."
)


def check(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-180 chars, single line, not blank."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line length {len(line)} out of range 1-180")
    if not line.strip():
        raise ValueError("line must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Exactly the chosen line, UTF-8, no trailing newline.
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write Grandma's funniest text to entry.txt.

The joke is a whole scene reported in her voice: the cousin teaches her
emojis, she sends the priest a skull by accident, and his deadpan
'amen' settles it. Church, family, a small tech mishap, and the formal
'Love, Grandma' sign-off on a text message are what make it sound like
a real grandmother rather than a generic one-liner.
"""

import os
from pathlib import Path

LINE = (
    "Your cousin taught me emojis. I sent the priest a skull by "
    "accident. He replied 'amen,' so we're fine. Love, Grandma"
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 120 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-120")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

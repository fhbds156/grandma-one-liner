#!/usr/bin/env python3
"""Write Grandma's funniest text to entry.txt.

The joke is a whole scene reported in her voice: the cousin teaches her
emojis, she sends the priest a skull by accident, and his deadpan
'amen' settles it. Church, family, a small tech mishap, and the formal
'Love, Grandma' sign-off on a text message are what make it sound like
a real grandmother rather than a generic one-liner.

Selection notes (candidate elimination summary):
- Pure tech-confusion lines (passwords, Wi-Fi, autocorrect) were cut:
  they read as generic grandma jokes anyone could write, with no
  specific family member or consequence to remember.
- Church-only lines were cut: the priest alone gives a setting but no
  mishap, so there is no turn and no punchline.
- Emoji-only lines were cut: sending the wrong emoji is the setup,
  not the joke; without a recipient who reacts, it ends flat.
- Lines ending on the mistake were cut in favour of ending on the
  priest's calm reply, because his 'amen' reframes the skull as
  forgiven and gives Grandma her unbothered conclusion, 'we're fine'.
- Longer drafts explaining who the cousin is or why she was texting
  the priest were trimmed: the gate is 120 characters, and the scene
  is funnier when every clause adds a new beat instead of backstory.
- The chosen line keeps four beats in 116 characters: lesson,
  accident, reply, verdict, plus the sign-off that sells the voice.
"""

import os
from pathlib import Path

# The selected line, exactly as it will be scored. It is split across
# two literals only for source readability; the joined value is the
# single 116-character line checked against the gate below.
LINE = (
    "Your cousin taught me emojis. I sent the priest a skull by "
    "accident. He replied 'amen,' so we're fine. Love, Grandma"
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 120 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted
    as part of the line.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-120")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if line != line.strip():
        # Leading or trailing spaces would waste gate characters and
        # could be trimmed differently by the scorer; reject them so
        # the scored text is exactly the text validated here.
        raise ValueError("entry must not have leading or trailing space")
    line.encode("utf-8")  # raises if the text is not encodable


def main() -> int:
    """Validate the line, write entry.txt, and verify it by read-back."""
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")

    # The harness points MAKEFUN_OUTPUT_DIR at its output folder; fall
    # back to /output when run outside the harness. Only create the
    # directory if needed: never chmod it, since it may be owned by
    # the harness and changing its permissions could break collection.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)

    # Best-effort readable permissions on the file itself. Some output
    # filesystems reject chmod, and that must not fail an otherwise
    # correct entry, so swallow OSError here.
    try:
        entry.chmod(0o644)
    except OSError:
        pass

    # Read the file back and compare bytes, so a truncated or altered
    # write is caught here rather than silently scored as a bad entry.
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

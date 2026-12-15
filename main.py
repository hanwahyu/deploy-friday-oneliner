#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt.

The program is deterministic: it always writes the same single line,
validates it against the bounty's 140-character limit, and reads the
file back to confirm what landed on disk matches the line exactly.
"""

from pathlib import Path

# The entry line. Keep it byte-for-byte identical; the joke relies on
# the escalating timestamps and the deadpan final word.
LINE = (
    "I deployed Friday 5:12pm; by 5:13 my own alert named me, paged me, "
    "cc'd my manager, and booked my Saturday. I wrote it. Flawless."
)

MAX_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise SystemExit with a clear message if the line is invalid."""
    if not line.strip():
        raise SystemExit("error: line is empty or only whitespace")
    if line != line.strip():
        raise SystemExit("error: line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("error: line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise SystemExit(
            f"error: line is {len(line)} characters, "
            f"over the {MAX_LENGTH}-character limit"
        )
    # Fail early if the line cannot be encoded as UTF-8.
    line.encode("utf-8")


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8", newline="\n")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE:
        raise SystemExit(
            "error: read-back check failed; "
            f"file contains {written!r}, expected {LINE!r}"
        )

    print(f"Wrote {len(LINE)}-character line to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

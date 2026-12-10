"""Write the competition entry to the make.fun output directory.

The entry text lives in entry.txt next to this file. This program copies it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt so the grader sees exactly
the text that was written, with no reformatting and no surprises.
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
MAX_ENTRY_CHARS = 140


def main() -> int:
    source = Path(__file__).resolve().parent / ENTRY_FILENAME
    raw = source.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_ENTRY_CHARS:
        print(
            f"entry.txt is {len(text)} characters, over the {MAX_ENTRY_CHARS} "
            "character gate",
            file=sys.stderr,
        )
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    target = Path(output_dir) / ENTRY_FILENAME
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write the original bytes back untouched: no newline translation,
    # no re-encoding, so the grader sees exactly the stored text.
    target.write_bytes(raw)
    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

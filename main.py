"""Washing machine one-liner entry.

Writes a single validated joke line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then verifies it by reading it back.
Standard library only. No arguments, no network.
"""

import os
import sys

JOKE = "I don't lose your socks \u2014 I keep them as payment for listening to you cry into the towels."

MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise ValueError unless the line is a valid single-line entry."""
    line.encode("utf-8")  # must be valid UTF-8
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def verify_written(path: str, expected: bytes) -> bool:
    """Return True iff the file at path holds exactly expected bytes."""
    with open(path, "rb") as fh:
        return fh.read() == expected


def main() -> int:
    try:
        validate(JOKE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = JOKE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    # Read-back verification: bytes on disk must equal the constant.
    if not verify_written(path, data):
        print("verification failed: entry.txt differs from JOKE",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(JOKE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

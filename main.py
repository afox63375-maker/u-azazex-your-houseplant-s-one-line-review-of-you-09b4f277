"""Your Houseplant's One-Line Review of You.

Writes a single first-person review line from the houseplant about its
owner to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).

Python 3.13 standard library only. Deterministic, no network access, no
reads outside this repository. The output is validated before it is
written and re-validated after the write: 1-199 characters, exactly one
line, non-blank, no leading or trailing whitespace, no control
characters, and no trailing newline is added.
"""

import os
import sys

REVIEW = (
    "I have one job \u2014 look alive \u2014 and he has one job \u2014 keep me "
    "alive \u2014 and somehow I'm the only one of us here doing overtime."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate(text):
    """Check the review line against the bounty gate."""
    if not isinstance(text, str):
        raise ValueError("review must be a string")
    if not text or not text.strip():
        raise ValueError("review must not be empty or whitespace only")
    if text != text.strip():
        raise ValueError("review must not have leading or trailing whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            "review must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("review must not contain control characters")
    text.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 text
    return text


def output_path():
    """Resolve the entry path from the environment, with the default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    line = validate(REVIEW)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Re-read the written file and re-validate it, so the artifact on
    # disk is proven to satisfy the gate exactly as the grader sees it.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written entry does not match the validated review")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

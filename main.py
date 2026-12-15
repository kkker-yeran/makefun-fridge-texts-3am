#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes one short line: the text message a fridge would send its
owner at 3am.
"""

import argparse
import os
import sys

ENTRY = (
    "3:07 am. you're not hungry, you're auditing the leftovers for "
    "respect. noodles passed. i kept them cold, the light on, and "
    "your secret safe."
)

MIN_LENGTH = 1
MAX_LENGTH = 160


def normalize(text):
    """Return the text with surrounding whitespace removed."""
    return text.strip()


def validate(text):
    """Raise ValueError unless text is a clean single line in range."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    return text


def build_entry():
    """Assemble and validate the final entry line."""
    return validate(normalize(ENTRY))


def write_entry(text, output_path):
    """Write text plus a trailing newline, creating parent dirs."""
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(output_path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the fridge's 3am text to a file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    try:
        line = build_entry()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    try:
        write_entry(line, args.output)
    except OSError as exc:
        print(f"error: could not write {args.output}: {exc}", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

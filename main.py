"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line to /output/entry.txt: the text an alarm clock
sends its owner at 5 A.M. instead of ringing.
"""

import os

ENTRY_LINE = (
    "I could have rung, but I wanted you to read your betrayal "
    "in writing. It's 5 A.M."
)
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def validate(line):
    """Check the entry against the contest gate before writing it."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_LENGTH:
        raise ValueError("entry line is longer than 140 characters")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry line must be a single line")
    if not line.endswith("."):
        raise ValueError("entry line must end with a period")
    return line


def output_path():
    """Grader path by default; env override exists only for local tests."""
    return os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH)


def main():
    line = validate(ENTRY_LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
        handle.write(chr(10))


if __name__ == "__main__":
    main()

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
    """Check the entry against the contest gate before writing it.

    The gate is strict: one non-blank line, 1 to 140 characters,
    no control characters anywhere (which also rules out an embedded
    newline or carriage return in the middle of the line), no leading
    or trailing whitespace, and exactly one final period so the line
    ends cleanly instead of trailing off with extra punctuation.
    """
    if not isinstance(line, str):
        raise ValueError("entry line must be text")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have surrounding whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError("entry line is longer than 140 characters")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry line must not contain control characters")
    if not line.endswith("."):
        raise ValueError("entry line must end with a period")
    if line.endswith(".."):
        raise ValueError("entry line must end with exactly one period")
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

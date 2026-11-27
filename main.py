#!/usr/bin/env python3
"""Write the chosen one-word Wi-Fi description to the grader's output file."""

import os
import unicodedata
from pathlib import Path

WORD = "Gaslighter"
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"


def validate_word(word: str) -> bytes:
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    if not 1 <= len(word) <= 64:
        raise ValueError("word must be between 1 and 64 characters")
    if len(word) > 20:
        raise ValueError("word must be at most 20 characters to pass the gate")
    if any(char.isspace() for char in word):
        raise ValueError("word must not contain whitespace")
    if any(unicodedata.category(char) == "Cc" for char in word):
        raise ValueError("word must not contain control characters")
    try:
        return word.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("word must be valid UTF-8 text") from error


def resolve_output_file() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(override) if override else DEFAULT_OUTPUT_DIR
    directory.mkdir(parents=True, exist_ok=True)
    return directory / OUTPUT_FILENAME


def main() -> None:
    payload = validate_word(WORD)
    target = resolve_output_file()
    if target.exists():
        target.unlink()
    target.write_bytes(payload)


if __name__ == "__main__":
    main()

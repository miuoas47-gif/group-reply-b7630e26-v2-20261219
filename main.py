#!/usr/bin/env python3
"""Write one reply designed to end a heated group-chat argument.

The line uses mock-parliamentary procedure: a long-muted member claims
standing, moves to adjourn, and names the screenshot-and-repost loop
everyone in the chat has already lived through.
"""

import os
from pathlib import Path

MESSAGE = (
    "As someone who muted this chat in 2021: motion to adjourn before "
    "someone screenshots this and posts it back as new evidence."
)
MAX_CHARS = 280
MAX_WORDS = 25


def validate(message: str) -> str:
    """Return the message unchanged, or fail loudly if it breaks a gate."""
    if not message.strip():
        raise ValueError("message must not be only whitespace")
    if not 1 <= len(message) <= MAX_CHARS:
        raise ValueError(f"message must be 1-{MAX_CHARS} characters")
    if len(message.split()) > MAX_WORDS:
        raise ValueError(f"message must be at most {MAX_WORDS} words")
    return message


def output_path() -> Path:
    """Resolve the entry path from the environment, with the gate default."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    message = validate(MESSAGE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # A single trailing newline; fixed content keeps runs byte-identical.
    path.write_bytes((message + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

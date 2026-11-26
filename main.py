#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one single-line fortune cookie message for a software engineer
to /output/entry.txt. Python 3 standard library only, deterministic,
no network access.
"""

import os

FORTUNE = "Your deploy will succeed on the first try. The rollback will succeed even faster."

MAX_CHARS = 120


def main() -> None:
    text = FORTUNE
    # Gate guard: the sealed scorer requires UTF-8 text of 1 to 120
    # characters, a single line, and not only white space.
    assert isinstance(text, str), "fortune must be a string"
    assert 1 <= len(text) <= MAX_CHARS, f"fortune is {len(text)} chars, must be 1..{MAX_CHARS}"
    assert "\n" not in text and "\r" not in text, "fortune must be a single line"
    assert text.strip(), "fortune must not be only white space"
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

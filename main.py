"""Writes the entry line: a phone battery at 3% delivering its verdict."""

import os

LINE = (
    "You watched a man pressure-wash a driveway for forty minutes at full "
    "brightness, then blamed me for dying during the two-factor code."
)


def validate(line: str) -> None:
    # Gate: one line, 1-200 characters, at most 25 words.
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    assert len(line.split()) <= 25, f"entry is {len(line.split())} words"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

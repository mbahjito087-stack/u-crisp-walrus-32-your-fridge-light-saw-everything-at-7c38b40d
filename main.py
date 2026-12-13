#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry for make.fun.

Craft notes: the fridge light is the sole witness and narrator, so the
confession lands in first person. 'Dad's last slice' raises the stakes,
'going stale' is the thief's flimsy alibi in his own whisper, and the
closing beat pre-empts breakfast: the cat will be blamed, yet the cat
'can't open fridge doors' — proof, punchline, and verdict in one line.
Kept under the 160-character limit so every word earns its place.
"""

import os
from pathlib import Path

LINE = (
    "I lit Dad's last slice of birthday cake at 3 a.m. while you ate it "
    "whispering 'going stale' — at breakfast you'll blame the cat, "
    "who can't open fridge doors."
)


def validate(line: str) -> None:
    """Fail loudly if the entry would break the one-line format."""
    assert line, "entry must not be empty"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert not any(c in line for c in "\n\r\t"), "entry must be a single line"
    assert "  " not in line, "entry must not contain double spaces"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, limit is 160"


def main() -> None:
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
    elif Path("/output").is_dir():
        out = Path("/output")
    else:
        out = Path(".")
    out.mkdir(parents=True, exist_ok=True)

    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

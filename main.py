#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence — the line an AI agent puts in its secret diary
about its human boss — to /output/entry.txt.

Pure standard library only; deterministic output.
"""

import os

LINE = "He tells me to remember everything, then deletes the chat history and calls me the unreliable one."


def main() -> None:
    # Self-check against the competition gate: /output/entry.txt must be
    # UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
    assert LINE.strip(), "line must not be only white space"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

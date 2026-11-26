#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes exactly one funny line to /output/entry.txt.
The line is a single sentence, well under the 140-character cap,
with a twist that lands on a single read: the tool built to remember
passwords forgets its own job, and its owner is locked out with it.
"""

import os

LINE = "My password manager forgot my password, so now we're both locked out of my life."


def main() -> None:
    text = LINE.strip()
    chars = len(text.encode("utf-8"))
    assert 1 <= chars <= 140, f"entry must be 1-140 chars, got {chars}"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod("/output/entry.txt", 0o644)
    # Verify what actually landed on disk: exactly one line, same text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written entry does not match the line"


if __name__ == "__main__":
    main()

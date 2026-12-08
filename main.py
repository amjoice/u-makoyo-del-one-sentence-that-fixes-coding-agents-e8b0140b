"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) targeting the
broken verification loop: coding agents that report a task done without
ever running the tests.
"""

from pathlib import Path

SENTENCE = (
    "Before you report a task done, run its tests and paste the output; "
    "reading the code is not verification."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

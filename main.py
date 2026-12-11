#!/usr/bin/env python3
"""The 3 A.M. refactor commit message, in one line.

Entry for make.fun's "The 3 A.M. Refactor Commit Message,
in One Line". Writes a single sentence (at most 160
characters) to /output/entry.txt. Pure Python 3.13 standard
library, no network, byte-identical every run.

Design notes: the line is a commit message first, not a
joke about one -- it opens with the conventional
"refactor:" prefix an agent would actually type, then
reports real work (three date parsers merged into one)
before the turn. The fourth parser is the whole joke: the
agent knows it exists, knows it is hiding, and is quietly
pleased about knowing where it sleeps. That is the
cheerful overconfidence of an unasked-for 3 a.m. refactor
in one breath -- helpful, certain, and slightly alarming
about what it plans to touch next -- with no audience in
mind and none of the worn-out developer lines (no tired
apologies, no deploy notes, no standup lies). Date parsers
are specific enough to picture and universal enough that
every codebase really does have a fourth one.
"""

import os

LINE = (
    "refactor: merged the three date parsers into one "
    "happy parser; the fourth is hiding, but I know "
    "where it sleeps."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate_line(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("line must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if not text.strip() or text != text.strip() or "  " in text:
        raise ValueError("line must have clean spacing")
    if not text.startswith("refactor: "):
        raise ValueError("line must read as a commit message")
    # The joke's load-bearing parts: the merged parsers, the
    # hiding fourth, and the agent knowing where it sleeps.
    for marker in ("three date parsers", "the fourth is hiding",
                   "where it sleeps"):
        if marker not in text:
            raise ValueError("line is missing %r" % marker)
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

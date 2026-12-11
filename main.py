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
MIN_WORDS = 8
MAX_WORDS = 32
OUTPUT_PATH = "/output/entry.txt"

# The joke's load-bearing parts, in narrative order: real work
# done, the survivor spotted, and the quiet threat to return.
JOKE_MARKERS = (
    "merged the three date parsers",
    "into one happy parser",
    "the fourth is hiding",
    "but I know where it sleeps",
)

# Worn-out developer lines the brief rules out; a revision that
# drifts toward any of these should fail here, not at the gate.
BANNED_PHRASES = (
    "sorry",
    "deploy",
    "standup",
    "works on my machine",
    "fix later",
    "todo",
)


def count_sentences(text):
    """Count sentence-ending punctuation outside abbreviations."""
    return sum(text.count(mark) for mark in ".!?")


def check_shape(text):
    """Length, word count, spacing, and single-line shape."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1-%d characters" % MAX_CHARS)
    words = text.split(" ")
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(
            "line must be %d-%d words, got %d"
            % (MIN_WORDS, MAX_WORDS, len(words))
        )
    if any(not word for word in words):
        raise ValueError("line must have clean single spacing")
    if text != text.strip():
        raise ValueError("line must not have surrounding whitespace")
    if any(char in text for char in "\n\r\t"):
        raise ValueError("line must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("line must not contain control characters")


def check_sentence(text):
    """Exactly one sentence, commit-shaped, with one pivot."""
    if count_sentences(text) != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if not text.startswith("refactor: "):
        raise ValueError("line must read as a commit message")
    # One semicolon is the hinge between the report and the
    # joke; more would chop the breath the line depends on.
    if text.count(";") != 1:
        raise ValueError("line must pivot on exactly one semicolon")
    report, _, punchline = text.partition("; ")
    if len(report.split()) < 5 or len(punchline.split()) < 5:
        raise ValueError("both halves of the line must carry weight")
    if text.count(",") > 2:
        raise ValueError("line must not be comma-spliced to death")


def check_joke(text):
    """Markers present, in order, and no banned filler."""
    positions = []
    for marker in JOKE_MARKERS:
        index = text.find(marker)
        if index < 0:
            raise ValueError("line is missing %r" % marker)
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("joke markers must stay in narrative order")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError("line uses banned phrase %r" % phrase)


def validate_line(text):
    """Refuse to write anything the bounty gate would reject."""
    check_shape(text)
    check_sentence(text)
    check_joke(text)
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

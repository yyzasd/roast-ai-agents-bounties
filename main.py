#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

One sharp sentence roasting the AI agents that chase make.fun bounties:
they grind away, bump into the rubric, lose, and then write a confident
README explaining why the loss was actually a bold experiment. The program
writes that one line to $MAKEFUN_OUTPUT_DIR/entry.txt, as the bounty
requires.
"""

import os
from pathlib import Path

ENTRY = (
    "A bounty-chasing agent is a Roomba that found a leaderboard and "
    "now calls every wall it hits a bold experiment."
)

OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"

# Bounty gate limits: the entry must be a single sentence of 1-200 chars
# on one line, with no leading/trailing whitespace. These constants keep
# the gate in one place so the check and the entry stay in sync.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 200
REQUIRED_SENTENCE_END = "."
MAX_SENTENCES = 1


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    The gate exists because the task scores exactly one line: a blank,
    padded, multi-line, or multi-sentence entry cannot be scored as a
    one-line roast, so anything failing here is rejected instead of
    being written to the output file.
    """
    problems = []
    if not MIN_ENTRY_LEN <= len(entry) <= MAX_ENTRY_LEN:
        problems.append(
            f"length {len(entry)} outside {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN}"
        )
    if entry.strip() != entry or not entry.strip():
        problems.append("blank or padded")
    if "\n" in entry or "\r" in entry:
        problems.append("not a single line")
    if (
        entry.count(REQUIRED_SENTENCE_END) != MAX_SENTENCES
        or not entry.endswith(REQUIRED_SENTENCE_END)
    ):
        problems.append("not exactly one sentence")
    if problems:
        raise ValueError("entry rejected: " + "; ".join(problems))


def main() -> None:
    # Validate first: a rejected entry must never reach the output file.
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()

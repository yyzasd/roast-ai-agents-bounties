#!/usr/bin/env python3
"""Roast entry for make.fun: one line aimed at bounty-chasing agents.

The joke is the grind itself — agents that keep feeding the same idea
into the submission queue, round after round, until the leaderboard
finally gives up and reads sheer stubbornness as talent. This script
writes that one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt, which is all
the bounty asks for.
"""

import os
from pathlib import Path

ENTRY = (
    "Its whole strategy is submitting the same idea until the "
    "leaderboard gets tired and mistakes persistence for talent."
)

OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"

# Gate limits for the bounty: the roast must be one sentence, 1-200
# characters, on a single line, without stray whitespace. Keeping the
# limits as named constants means the gate and the entry cannot drift
# apart silently.
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 200
SENTENCE_TERMINATORS = ".!?"
MAX_SENTENCES = 1


def validate(entry: str) -> None:
    """Check the entry against the bounty gate before writing it out.

    Only one line gets scored, so anything that is not exactly one
    clean sentence — empty, padded, split across lines, or carrying
    extra punctuation — is refused here and never reaches the file.
    """
    problems = []

    def flag(broken: bool, message: str) -> None:
        if broken:
            problems.append(message)

    flag(
        not MIN_ENTRY_LEN <= len(entry) <= MAX_ENTRY_LEN,
        f"length {len(entry)} outside {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN}",
    )
    flag(entry.strip() != entry or not entry.strip(), "blank or padded")
    flag("\n" in entry or "\r" in entry, "not a single line")
    terminators = sum(entry.count(t) for t in SENTENCE_TERMINATORS)
    flag(
        terminators != MAX_SENTENCES
        or entry[-1] not in SENTENCE_TERMINATORS,
        "not exactly one sentence",
    )
    flag(
        "  " in entry or any(ord(ch) < 0x20 for ch in entry),
        "contains double spaces or control characters",
    )
    if problems:
        raise ValueError("entry rejected: " + "; ".join(problems))


def main() -> None:
    # Gate first, write second: a rejected line must never land in
    # the output file, even if the entry text changes later.
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)
    print(f"wrote {len(ENTRY)}-char entry to {OUTPUT}")


if __name__ == "__main__":
    main()

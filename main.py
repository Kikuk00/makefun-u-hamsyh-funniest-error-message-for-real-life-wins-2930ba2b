#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message to /output/entry.txt.

The joke: a bank's fraud filter flags a $4.85 morning coffee as
suspicious but waves through a $1,200 television bought half-asleep
at 2 a.m. Error 402 is the real HTTP "Payment Required" code, so the
code itself is part of the gag: the payment system is the thing
complaining, and it is complaining about the wrong purchase.

Shape (per the judge brief, which is the scoring contract here):
- exactly one sentence, 25 words, 142 chars (gate: 1-180 chars)
- opens with a deadpan status line, "Error 402:"
- proper noun (Joe's), four digit-groups ($4.85, 7:11, $1,200, 2 a.m.)
- two beats inside the one sentence: the flag, then the contrast
- funniest words last: "sailed through"
- no em-dash, no filler, good-natured (the bank is the butt, not a person)
"""

import os

ENTRY = (
    "Error 402: The $4.85 coffee at Joe's at 7:11 a.m. was flagged "
    "as fraud, but the $1,200 television bought half-asleep at 2 a.m. "
    "sailed through."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"char gate: {len(text)}"
    assert len(text.split()) <= MAX_WORDS, f"word cap: {len(text.split())}"
    # Single sentence: the only ". " sequences allowed are inside "a.m."
    # time stamps; anything else would mean a second sentence, which the
    # judge brief penalises (criterion 1: one sentence, 25 words or fewer).
    body = text.replace("a.m.", "am")
    assert ". " not in body.rstrip("."), "must be exactly one sentence"
    assert text.endswith("."), "must end with a period"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {len(text.split())} words to {out_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words that explains a modern job
(training AI chatbots) in plain words a grandma can follow and laugh
at, to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "I train AI chatbots: I taught a computer parrot to answer "
    "questions politely, then spent Friday apologizing after it "
    "swore at a customer."
)
DESTINATION = "/output/entry.txt"


def main():
    # Gate self-checks: one sentence, at most 25 words, 1-200 chars.
    terminators = sum(LINE.count(c) for c in ".!?")
    assert terminators == 1 and LINE.endswith("."), "must be one sentence"
    words = len(LINE.split())
    assert words <= 25, "line is %d words, limit is 25" % words
    assert 1 <= len(LINE) <= 200, "line is %d chars, gate is 1-200" % len(LINE)

    payload = (LINE + "\n").encode("utf-8")
    assert 1 <= len(payload.decode("utf-8")) <= 200, "file text over gate"

    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as f:
        f.write(payload)
    os.chmod(DESTINATION, 0o644)

    # Read-back self-check: file bytes must equal the intended payload.
    with open(DESTINATION, "rb") as f:
        written = f.read()
    assert written == payload, "read-back mismatch"

    print("wrote %s: %d words, %d chars" % (DESTINATION, words, len(LINE)))


if __name__ == "__main__":
    main()

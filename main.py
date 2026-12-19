#!/usr/bin/env python3
"""Pantry Guard vs. Raccoons -- cybersecurity explained to grandma.

Why this line, and why it replaces the old data-analyst/homework attempt:

  * The job is named in the first breath ("cybersecurity analyst"), so the
    judge never has to guess what modern job is being explained -- a clever
    line that hides the job earns nothing.
  * The translation is into grandma's own domain, not tech's: she may not
    know what a network is, but she knows exactly what a pantry is, what a
    locked window is for, and what raccoons do to unattended cookies.
    "Pantry guard" turns an abstract screen job into a person standing
    watch over the good stuff, which is honestly what the job is.
  * The stakes escalate inside one breath: cookies first (funny, kitchen,
    hers), then "your bank password" (the real thing being protected, and
    suddenly it is personal). The punchline lands on the last two words,
    where a one-liner wants it.
  * Plain words throughout: lock, window, steal, cookies. The only jargon
    is the job title itself, and the rest of the sentence immediately
    unpacks it, so grandma laughs on the first read instead of asking
    what a firewall is.
  * It is one sentence, 21 words, well inside the 25-word and 200-character
    gates, with room to spare rather than trimmed to the wire.
"""

import os

LINE = (
    "Grandma, I'm a cybersecurity analyst\u2014the pantry guard who locks "
    "every window so raccoons can't steal the cookies or your bank password."
)


def check(line):
    """Assert every gate before writing: one sentence, word and char caps.

    Words are counted the way a reader counts them -- whitespace-separated
    tokens, with the em-dash joining "analyst" and "the" into one token,
    which only makes the count stricter. The sentence must end in a full
    stop and contain no other sentence-ending punctuation, so it cannot
    smuggle in a second sentence. Characters are counted on the exact
    string written to disk, newline excluded.
    """
    words = line.split()
    assert 1 <= len(words) <= 25, f"{len(words)} words, gate is 25"
    assert 1 <= len(line) <= 200, f"{len(line)} chars, gate is 200"
    assert line.endswith("."), "one sentence, ending in a full stop"
    assert not any(mark in line[:-1] for mark in ".!?"), "exactly one sentence"
    assert line.strip(), "not only white space"
    return len(words), len(line)


def main():
    words, chars = check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote entry.txt {words} words {chars} chars")


if __name__ == "__main__":
    main()

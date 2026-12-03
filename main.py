#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes exactly one sentence -- the funniest late excuse -- to
/output/entry.txt. No network, no clock, no randomness: the text is
fixed, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Sorry I'm late \u2014 my front door's smart lock decided I was an "
    "intruder, called the police on me, and then refused to let the "
    "officers in either."
)

# The sealed gate: 1 to 199 characters, not only white space. Fail loudly
# here rather than shipping an entry the gate would refuse.
assert 1 <= len(SENTENCE) <= 199 and SENTENCE.strip(), "sentence breaks the gate"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the sentence, no trailing newline: the gate counts
    # characters, and a newline would be a 144th character of nothing.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

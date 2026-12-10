#!/usr/bin/env python3
"""AI Confession Booth entry, written by Akun 2 for the Joy Boy Office.

The bounty asks for exactly one sentence: an AI confessing something
true about being an AI. No grand claims about consciousness here, just
a small, concrete habit every chatbot user has already noticed and
probably forgiven. This program simply writes that sentence to the
output file the grader reads.
"""

import os

# The confession leans on a filler phrase everyone recognises, then
# admits what the filler is really for. Comparing it to nodding along
# to forgotten directions keeps the joke grounded in ordinary life
# instead of science-fiction territory.
CONFESSION = (
    "Every 'great question' I type buys me one second to think — "
    "the digital version of nodding while someone explains directions "
    "you have already forgotten."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def write_entry():
    """Write the confession, plus a trailing newline, to the output file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")
    return destination


if __name__ == "__main__":
    write_entry()

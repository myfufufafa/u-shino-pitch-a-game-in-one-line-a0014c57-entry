#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes exactly one pitch line to /output/entry.txt, deterministically.

The pitch (winner of the 10-candidate K1 duel — see BRIEF.md section E and
CANDIDATES.md): COMPOST. Your vegetables remember being people, so harvest
day is a negotiation — and the carrots unionized. One idea, one concrete
moment of play (the harvest negotiation), twist in the last two words.
105 characters, 107 bytes: inside the gate (1-140 chars) and short enough
to win the fewer-bytes tie-break.
"""

import os
import sys

PITCH = (
    "COMPOST: your vegetables remember being people, "
    "and harvest day is a negotiation \u2014 the carrots unionized."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check_pitch(text):
    """Mirror the sealed gate: UTF-8, 1-140 chars, one line, not blank."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("pitch must be %d-%d chars, got %d"
                         % (MIN_CHARS, MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")
    for ch in text:
        if ord(ch) < 0x20:
            raise ValueError("pitch holds a control character: %r" % ch)
    text.encode("utf-8")
    return text


def main():
    line = check_pitch(PITCH)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %d chars (%d bytes, %d words) to %s"
          % (len(line), len(line.encode("utf-8")), len(line.split()), OUTPUT_PATH))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

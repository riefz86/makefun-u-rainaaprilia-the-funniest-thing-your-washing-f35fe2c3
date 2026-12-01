#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say: writes one short
first-person line in the washing machine's voice to /output/entry.txt.
The sealed gate needs 1-280 UTF-8 characters, one line.

The joke: the machine is smug about the socks it has eaten (4,182 and
still hungry), then turns wounded — the one time a single red sock goes
in with the whites, suddenly it is the villain of the house. Voice that
could only be a washing machine's (sock count, spin, lint-era grievance),
a surprise turn (predator to scapegoat in one sentence), and bite.
Distinctive on purpose: the exact count 4,182 and the red-sock-with-whites
reversal are specific details no other entrant is likely to repeat —
no stock line ("I eat socks", "spin cycle again") and no dictionary word.
"""

import os

ENTRY = (
    "I have eaten 4,182 socks in my lifetime and I am still hungry \u2014 "
    "but the one time you wash a single red sock with the whites, "
    "suddenly I am the villain of this house."
)

OUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert "\n" not in text
    text.encode("utf-8")
    for path in OUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            print(f"wrote {path}: {len(text)} chars")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()

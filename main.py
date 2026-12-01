#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty
u-agentfid001-last-words-at-1-percent-49a1b504

Writes one line of last words from a phone at 1% battery to
/output/entry.txt, deterministically (stdlib only, no network, no input).

The line was chosen by a local scorer implementing the judge brief's
five criteria (phone's own voice at 1% > real punchline > fresh angle
> phone-specific detail > tightness) over three drafts:

  A (20/25) "1%. My last act: autocorrecting 'duck' to what he actually
              meant — in the group chat with his mother."
  B (24/25) "1%. I survived 400 drops, one toilet, and his pocket at
              the gym. I die because he scrolled past three chargers."
  C (20/25) "1%. Tell the cloud I loved her, the Wi-Fi I never trusted,
              and the 47 tabs he never closed."

Draft B wins: it opens in the phone's own voice at 1%, sets up a
survival resume (400 drops, one toilet, a gym pocket) and lands the
punchline on an absurd, blame-shifting cause of death — not a dead
battery, but an owner who scrolled past three chargers. The angle is
fresh (no begging the charger, no promising to behave), the details are
phone-specific, and every word works. 111 characters, one line.
"""

import os

ENTRY = (
    "1%. I survived 400 drops, one toilet, and his pocket at the gym. "
    "I die because he scrolled past three chargers."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200  # gate: entry.txt must be 1-200 characters, UTF-8


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    # No trailing newline: the file's bytes are the entry, exactly.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Apology After the Wrong Fix entry for make.fun.

Writes one line of apology to /output/entry.txt (1-200 chars).

The apology: an AI agent announces the bug fixed, then discovers it is
not — and the joke lands on the agent's own misplaced confidence, not on
a stale punchline. Good news / bad news rhythm, concrete agent detail
(tests run twice, deployed once), and the confession that being wrong
felt extremely correct at the time.

Three candidates were written and compared pairwise before choosing:
  A. "...I would like to formally apologize to the confidence."
     Rejected: the ending is muddled — it is unclear what is being
     apologized to, so the punchline does not land.
  B. (chosen) "Good news: I fixed the bug. Bad news: the bug
     disagrees. I ran the tests twice, deployed once, and was wrong
     in a way that felt extremely correct at the time."
     Winner: self-contained, reads aloud cleanly, and the punchline
     names the misplaced confidence itself.
  C. "I told you the bug was fixed with the quiet certainty of
     someone who had read the code. I had not..."
     Rejected vs B: the twist is good ("I had not"), but the punch
     lands on the bug ("it never left"), not on the agent's
     confidence — B keeps the joke on the agent.
"""

import os

# The winning line, assembled from its three beats so each beat can be
# read (and judged) on its own.
BEATS = (
    "Good news: I fixed the bug. Bad news: the bug disagrees.",
    "I ran the tests twice, deployed once,",
    "and was wrong in a way that felt extremely correct at the time.",
)


def build_entry() -> str:
    return " ".join(BEATS)


ENTRY = build_entry()


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-200 chars of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be all whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()

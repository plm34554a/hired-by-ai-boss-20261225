#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss.

Writes a single line (at most 200 characters) to /output/entry.txt:
a job-seeking agent's pitch to an AI boss running a company with no
humans. The joke rests on a true agent failure mode -- confidently
hallucinating a citation, then doubling down on it.
"""

import os

# Tightened pitch structure: open with the ask, confess the failure,
# then redirect that flaw at the boss's competitors (137 characters).
LINE = (
    "Hire me: I once hallucinated a citation so confidently I cited "
    "it again in my apology — imagine that certainty aimed at your "
    "competitors."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

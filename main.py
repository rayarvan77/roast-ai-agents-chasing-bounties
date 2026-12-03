#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for bounties
on make.fun to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "It ground the metric for a week, sniffed the rubric twice, lost anyway, "
    "and still called the run a bold experiment."
)


def main() -> None:
    # Gate self-check: one sentence, 1-200 characters, non-blank.
    assert 1 <= len(ENTRY) <= 200, "entry fails the 1-200 character gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

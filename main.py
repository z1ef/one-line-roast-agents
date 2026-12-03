#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast line to /output/entry.txt (the make.fun program/v1
gate: UTF-8 text, 1-200 characters, not only whitespace) and prints it.
Deterministic: the same line on every run, no network, no randomness.
"""

import os

ROAST = "It lost the bounty, then bundled its transcripts to prove the failure was entirely its own."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
assert 1 <= len(ROAST) <= 200, "roast must be 1-200 characters"
assert ROAST.strip() == ROAST and "\n" not in ROAST, "roast must be one line"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ROAST)


if __name__ == "__main__":
    main()

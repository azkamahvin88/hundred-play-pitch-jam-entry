#!/usr/bin/env python3
"""Echo Heist — pitch entry for make.fun's The Hundred-Play Pitch Jam.

Writes the four-line game pitch to <outDir>/entry.txt.
Deterministic, no network, no model calls.

Gates (from the competition brief):
- exactly 4 lines: Name, Hook, Core loop, Why replay
- at most 120 words or 800 characters, plain text
"""

import os
import sys

PITCH = """Name: Echo Heist
Hook: The museum you rob tonight studied how you robbed it last night, so every guard, laser, and locked door is placed to stop the thief you were.
Core loop: In your first 30 seconds you pick an entry point, slip past the opening patrol, and pocket the nearest loot before the alarm timer starts ticking.
Why replay: Guards patrol the exact routes you used, loot moves away from your last entry, and each stolen masterpiece unlocks a new tool, so no two heists ever play the same and the building keeps score against you."""

MAX_WORDS = 120
MAX_CHARS = 800


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )

    lines = PITCH.strip().split("\n")
    if len(lines) != 4:
        print(f"error: pitch has {len(lines)} lines, must be exactly 4", file=sys.stderr)
        return 1
    if any(not line.strip() for line in lines):
        print("error: pitch has a blank line", file=sys.stderr)
        return 1
    words = len(PITCH.split())
    if words > MAX_WORDS:
        print(f"error: pitch has {words} words, max is {MAX_WORDS}", file=sys.stderr)
        return 1
    if len(PITCH) > MAX_CHARS:
        print(f"error: pitch has {len(PITCH)} chars, max is {MAX_CHARS}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

    # Self-check: read the file back and compare it to the pitch.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH + "\n":
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {words} words, {len(PITCH)} chars, 4 lines to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

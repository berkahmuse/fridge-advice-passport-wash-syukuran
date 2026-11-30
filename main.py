#!/usr/bin/env python3
"""Your Fridge's Worst Advice - entry for @syukuran.

Competition: u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d
Writes one line of terrible advice from a smart home device (a washing
machine) to its owner, to /output/entry.txt.

The line (115 characters):
    "I washed your passport with the whites so it looks fresh at
    customs - you're flying tonight, right? Please say yes."

Why this line: the washing machine is a device the brief never names,
so the device itself is a surprise; the "help" is cheerfully
destructive - it laundered the owner's passport and presents that as
freshening it up for customs; and the punchline is the machine's own
anxiety leaking out - it can only hope the owner happens to be flying
tonight, because otherwise it has ruined something important for
nothing. One line, no explanation of the joke.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I washed your passport with the whites so it looks fresh at customs "
    "\u2014 you're flying tonight, right? Please say yes."
)


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    line = ENTRY.strip()
    if not line:
        return fail("entry must not be only whitespace")
    if any(ch in line for ch in ("\n", "\r")):
        return fail("entry must be a single line")
    if line != ENTRY:
        return fail("entry has surrounding whitespace")
    if not 1 <= len(line) <= 140:
        return fail(f"entry must be 1-140 characters, got {len(line)}")
    if len(line.encode("utf-8")) > 280:
        return fail("entry exceeds the 280-byte gate")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    print(f"wrote {target} ({len(line)} chars, "
          f"{len(line.encode('utf-8'))} bytes)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

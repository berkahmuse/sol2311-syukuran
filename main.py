#!/usr/bin/env python3
"""SOL Tomorrow entry: dip-buyer limit-bid call.

Writes one sentence to /output/entry.txt (OUTPUT_DIR redirects
locally). Standard library only; byte-identical on every run.
Spot context at build time: SOL near $62.52, up about 6% from a
$58.76 open, high $63.27, after a double-digit weekly drop.
The call trusts sidelined dip buyers, not momentum chasers.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow, Dec 10, at $64.35: dip buyers who missed "
    "the run from $58.76 stack limit bids under $62, and every "
    "shallow pullback gets bought."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must fit the 160 character gate")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

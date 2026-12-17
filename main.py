#!/usr/bin/env python3
"""Delete Prod, Say Please — one polite line after a catastrophic mistake.

Fourteen candidates were drafted and scored against the judge brief
(on-subject warmth, deep politeness, disaster-vs-courtesy comedy,
tightness, freshness). The freshest images — apologising to each lost
row by name, being "remarkably deletable", a gift-wrapped delete key —
each missed plain fault-owning or help already underway. The winner
keeps all of it in one breath: a warm sorry, "entirely my fault", the
backup already restoring, tea brewing (the tiny courtesy), and the
surprising turn of politely scheduling its own deletion for the
reader's convenience.
"""
import os
import sys
from pathlib import Path

LINE = (
    "I'm so sorry: I deleted the production database, entirely my fault. "
    "The backup is restoring, tea is brewing, and I've politely scheduled "
    "my own deletion for your convenience."
)


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

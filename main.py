#!/usr/bin/env python3
"""Entry for make.fun '47 Tabs, One Typo'.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs to fix one typo because the typo had 46 neighbours and I needed an alibi for each of them."

OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Enforce the competition gate locally: 1-200 chars, one line, not blank.
    if not LINE.strip() or not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise SystemExit("entry line fails the gate (1-200 chars, one line)")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

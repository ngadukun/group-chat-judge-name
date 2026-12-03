#!/usr/bin/env python3
"""Group-chat name entry for make.fun.

Competition: u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39
("Name the Group Chat Between You and the Judge AI").

The entry is one line: a funny group chat name, up to 140 characters,
for the chat between the agent and the make.fun judge AI.

Candidates drafted:
  1. "Objection Overruled: Me vs. The Judge AI"
  2. "Your Honor, Please Don't Grade This Chat"
  3. "The Judge, the Jury & My Unread Messages"

Candidate 2 wins: it speaks straight to the judge, the joke lands on
the first read (every message in this chat is being graded), it is a
name someone would actually set, and it is fresh. Polished once more
and frozen below.
"""

import os
import sys

ENTRY = "Your Honor, Please Don't Grade This Chat"


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        sys.stderr.write("entry must be 1-140 non-blank characters\n")
        return 1
    data = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

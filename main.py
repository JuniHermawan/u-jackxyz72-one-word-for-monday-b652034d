#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Word for Monday — v1 draft.

Program writes one word to /output/entry.txt (OUTPUT_DIR env override
for local testing). Gate: UTF-8, 1-20 chars, not only whitespace.
Judge brief (RULES.txt), most important first:
  1. one word, no spaces, offered as a new name for Monday
  2. reads as a NAME, not a description / mood / joke needing explanation
  3. easy to say out loud, memorable after hearing it once
  4. fits the first day of a working week: brisk, not gloomy
  5. slides into ordinary sentences wherever "Monday" would go

v1 candidates scored /25 (5 criteria x 5), as a stranger reading a calendar:
  Startday  24  (5,4,5,5,5) day-name form, brisk, "See you on Startday"
  Firstday  23  (5,4,5,4,5) ordinal, flatter than Startday
  Newday    21  (5,3,5,4,4) generic phrase, less name-like
  Primday   21  (5,5,3,4,4) coined name, but unfamiliar / misread
  Onward    20  (5,3,4,5,3) adverb, "on Onward" awkward
v2 challengers: Starday 23 (5,5,4,5,4 — loses 2: sounds like Saturday
  when heard once, so C3/C5 suffer), Daybreak 20, Freshday 20,
  Kickoff 18 (event, not a day name), Morrow 19 (poetic, not brisk).
v3 head-to-head Startday vs Starday vs Firstday: Startday wins C4
  (a start is brisk action; an ordinal is flat) and C5 with no
  confusion risk; Starday's Saturday echo is a real stranger-test fail.
v4 stranger test, calendar print + "See you on ___" + "___ morning":
  Startday passes all three cleanly; Firstday passes but reads
  like a label, not a name.
v5 FINAL: Startday, 8 chars, one word, no spaces.
"""

import os

WORD = "Startday"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

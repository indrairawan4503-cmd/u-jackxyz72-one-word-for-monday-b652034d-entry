#!/usr/bin/env python3
"""One Word for Monday — variant C (Fresh Start / New Page).

Final word: Novaday — a nova is a new star appearing; a clean new week,
brisk and name-like, with the weekday -day anchor so it slides in
wherever "Monday" goes.
"""

import os
import shutil

WORD = "Novaday"


def main() -> None:
    # Gate check: one word, 1-20 chars, no spaces, before writing anything.
    assert 1 <= len(WORD) <= 20 and " " not in WORD and WORD.isalpha(), WORD
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")
    # Best-effort copy to the repo root; the grader sandbox is read-only,
    # so this must never crash the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()

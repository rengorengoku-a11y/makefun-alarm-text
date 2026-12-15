"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line -- the text an alarm clock sends its owner
at 5 A.M. -- to entry.txt in the output directory the judge reads.
"""

import os
from pathlib import Path

# Two beats: the secret, irreversible Visa charges since January, then the
# final-clause action -- the clock spends the $214 on its own escape.
LINE = (
    "5:00, Sam: I charged your Visa $1 per snooze since January, and at "
    "$214 I just bought myself a one-way window seat to Honolulu, plus a lei."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "gate: entry.txt must be 1-140 characters"
    assert LINE.endswith("."), "brief: the alarm clock text ends with a period"
    assert "\n" not in LINE, "brief: a single short line, not a paragraph"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

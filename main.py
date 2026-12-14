"""Clocked Out at 7 A.M.

A tiny, deterministic entry for a one-line comedy bounty. The joke is
told by the alarm clock itself: it did its job loudly, endured the
snooze button again and again, got launched across the room, and only
then decided its shift was over. The closing pun turns the clock's
surrender into the excuse.

Running this module writes that single line, followed by one trailing
newline, to ``entry.txt`` inside the directory named by the
``OUTPUT_DIR`` environment variable (``/output`` by default). It uses
only the Python standard library and produces the same output on every
run.
"""

import os
from pathlib import Path

# The whole entry: one English line, comfortably inside the 200-character
# limit, with the alarm's own grievances stacked up before the punchline.
LINE = (
    "I screamed at 7 A.M. until my batteries begged for mercy; "
    "after your ninth snooze and a flight across the room, I clocked out."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

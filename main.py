#!/usr/bin/env python3
"""Writes one half-asleep bargaining line for the morning alarm."""

import os
from pathlib import Path


# The plea needs sleepy arithmetic, not another plain snooze promise.
muttered_plea = (
    "Wait wait, I closed my eyes at 2:47, that was one blink, "
    "not a whole night — you still owe me six hours."
)


def drop_the_line() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(muttered_plea, encoding="utf-8")


if __name__ == "__main__":
    drop_the_line()

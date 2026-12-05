#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I could
send back to myself at 2:14 a.m., moments before the 50x $PEPE long that
dumped 41% in nine minutes.

The line is addressed to my past self, names the exact moment, the exact
stake, and the exact outcome -- the one fact that would have stopped the
trade cold. No paragraphs, no explanation, one line only.
"""

from __future__ import annotations

import os
from pathlib import Path

# The line. One line, no trailing explanation, inside the 1-280 char gate.
# Every number in it is the trade's own: the hour, the stake, the leverage,
# the coin, the size of the dump, and how fast it happened.
LINE = (
    "Hey, past me — 2:14 a.m., $4,200 of rent money, 50x long on a $PEPE "
    "wick that dumps 41% in nine minutes: close the tab, go to sleep, and "
    "stop pretending the chart loves you back."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    # Read it back: what the judge sees must be exactly the line, byte for
    # byte, with no stray newline or whitespace added on the way out.
    assert entry_path.read_text(encoding="utf-8") == text


if __name__ == "__main__":
    main()

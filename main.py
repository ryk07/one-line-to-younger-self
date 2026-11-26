#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes the single line this writer would send back to his younger self
to /output/entry.txt (stdlib only, no network, no files read).

The line is one breath on purpose: a concrete memory (a stolen bike at
twelve), a turn nobody sees coming (the thief becomes the best man at
thirty), and the payoff lands in the advice itself.
"""

import os
from pathlib import Path

LINE = (
    "Kid, the boy who stole your bike at twelve will be your best man "
    "at thirty \u2014 so don't punch him quite so hard."
)


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text; fail loudly
    # instead of writing an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

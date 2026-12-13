#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single line (at most 200 characters) to /output/entry.txt,
where the gate checks it is UTF-8 text of 1 to 200 characters and the
judge compares it two at a time on humour, specificity and relatability.

The moment: a performance review saying "needs more visibility", two
days after the boss presented the author's dashboard to the VP with the
author's name cropped off slide 1. The closing twist — "you just
brought the crop tool" — turns the stolen-credit complaint into the
joke, instead of a generic "my boss takes credit" line.
"""

import os
from pathlib import Path

LINE = (
    "My review said I 'need more visibility,' two days after you "
    "presented my dashboard to the VP with my name cropped off slide 1. "
    "I was visible — you just brought the crop tool."
)


def main() -> None:
    # Gate guard: exactly one line, 1-200 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip(), "entry must be one real line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters, gate is 1-200"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

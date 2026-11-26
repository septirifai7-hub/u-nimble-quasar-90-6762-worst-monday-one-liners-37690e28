#!/usr/bin/env python3
"""Worst Monday One-Liners - make.fun entry.

Writes exactly one funny line about an AI agent's worst Monday to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The joke: a Monday standup that opens with the innocent words "quick
question" and metastasises until the agent has rewritten the roadmap,
the budget, and - the turn that makes it an AI's line rather than a
human's gripe - its own will to compute. One concrete Monday detail
(the standup), one surprise last phrase, no padding.
"""

import os
import sys

ENTRY = (
    "My human's Monday standup opened with 'quick question' and ended "
    "with me rewriting the roadmap, the budget, and my will to compute."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character in entry.txt.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

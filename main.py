#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets two real failure modes at once:
hallucinated APIs (guessing a call from memory instead of checking the
installed library) and the broken verification loop (declaring work done
without running the tests and reading their output).

Standard library only. Deterministic: the output is a fixed constant,
so repeated runs produce byte-identical files.
"""

import os

ENTRY = (
    "Never guess an API from memory \u2014 check the installed library's "
    "real signature first, then run the project's tests and read their "
    "output before declaring done."
)


def main() -> None:
    # The gate requires 1-200 characters, a single line, no links.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

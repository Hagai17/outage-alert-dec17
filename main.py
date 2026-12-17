#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason.

The entry is deliberately tiny: the joke has to survive being pasted into
a team chat at 3 a.m., so there is no setup, only the alert itself.
"""

import os
import sys
from pathlib import Path

# The gag: the monitoring stack is now paging itself about its own paging,
# so the alert has become a loop with no human left in it.
# Three words carry the whole incident report, and the bracketed aside
# delivers the diagnosis -- the pager did not just fire, it recursed.
ENTRY = "Alerts alerting alerts (pager achieved recursion)"


def validate(line: str) -> list[str]:
    """Return a list of broken rules; an empty list means the entry is valid."""
    problems: list[str] = []

    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")

    if not 1 <= len(line) <= 140:
        problems.append(f"entry must be 1-140 characters (got {len(line)})")

    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8")

    if "(" not in line or not line.rstrip().endswith(")"):
        problems.append("entry must end with a parenthetical reason")
        return problems

    head, _, tail = line.partition("(")
    words = head.split()
    if len(words) != 3:
        problems.append(
            f"exactly three words must precede the parenthesis (got {len(words)})"
        )

    reason = tail[:-1].strip() if tail.endswith(")") else ""
    if not reason:
        problems.append("parenthetical reason must not be empty")
    if "(" in reason or ")" in reason:
        problems.append("parenthetical reason must not contain nested parentheses")

    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

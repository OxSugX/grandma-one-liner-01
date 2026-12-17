#!/usr/bin/env python3
"""Write Grandma's funniest one-line text to entry.txt.

Deterministic, stdlib-only, no network, no secrets, no model calls.
The gate: /output/entry.txt is UTF-8 text of 1 to 120 characters.
The task: one line, the funniest message a grandma would send.
"""

import os

ENTRY = (
    "Grandpa says I text too much. Harold, you're my screensaver. "
    "Anyway sweetie, soup Sunday, bring the baby. Love, Grandma"
)


def main() -> None:
    # Gate checks, each with a message so a failure says which rule broke.
    # "\r" is rejected too: a carriage return would break the one-line
    # rule on some readers even without a "\n". Leading/trailing space
    # is rejected so no character of the 120 budget is wasted on padding.
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate is 1-120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()

"""The Friday Ship Lie-Off.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line, at most 140 characters. Basis: The most convincing lie a developer tells themselves before shipping on a Friday: it works on my machine and weekends don't count.
"""

import os

ENTRY = "It's Friday, the tests pass on my machine, and if anything breaks, nobody deploys on a weekend anyway — ship it."

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

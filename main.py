"""The Friday ship lie, told in one sentence.
It works on my machine, and weekends don't count.
"""
import os

ENTRY = "It's Friday, the tests pass on my machine, and if anything breaks, nobody deploys on a weekend anyway — ship it."

assert ENTRY, "entry must not be empty"
assert ENTRY.endswith("ship it."), "entry must end on the punchline"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

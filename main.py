import os

ENTRY = "You've reached Miso. I'm asleep in the box the bed came in. Leave a message, I'll knock it off the counter at 4 a.m."

assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of bounds (1-120)"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

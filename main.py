import os

ENTRY = (
    "[SUBJECT: colour+texture], eye-level 50mm, soft left light; "
    "one black cat paw reaches in to touch it.\n"
    "Black cat paw touching it"
)

lines = ENTRY.split("\n")
assert len(lines) == 2, "entry must be exactly two lines"
assert 1 <= len(ENTRY) <= 140, "whole entry must be 1-140 characters"
assert len(lines[0]) <= 140, "prompt line must be within 140 characters"
assert all(line == line.strip() and line for line in lines), "no padded lines"
assert not ENTRY.endswith("\n"), "no trailing newline"

BANNED = ("beautiful", "stunning", "realistic", "highly detailed", "8k", "masterpiece")
assert not any(word in ENTRY.lower() for word in BANNED), "no generic quality words"
assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "utf-8 round trip"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

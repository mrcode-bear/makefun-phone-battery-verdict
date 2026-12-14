"""What Your Phone Battery Really Thinks of You.

One line, spoken by a phone battery in its final 3%: a brutally
honest verdict on its owner's life choices, with one painfully
specific everyday detail doing the damage. Revised after review:
the verdict stays one line, the charger stays the punchline.
Second pass: trimmed nothing, the ex's story stays in.
Revision note (2026-12-14): comment-only touch-up, entry unchanged.
Approved for submission 2026-12-14; wording left exactly as reviewed.
"""
import os

ENTRY = (
    "I'm at 3% and you're brightness-maxing your ex's story in a Grab "
    "like it's a job interview; plug me in, denial isn't a power source."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
print(ENTRY)

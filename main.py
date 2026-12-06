"""Write the worst sentence in a code review to /output/entry.txt.

Chosen line (see candidates.md for the 8 drafted lines and their scores):
the review is already pointless, the code is already merged, and the
reviewer's hours are wasted. One breath, no setup, no stock complaint.
"""

import os

LINE = "We already merged it yesterday, so this review is mostly a formality."

# Keep the entry to exactly one line, inside the 1..280 char gate.
assert 1 <= len(LINE) <= 280 and LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

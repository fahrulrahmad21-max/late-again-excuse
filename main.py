"""Entry for "Late Again: Funniest One-Line Excuse".

Writes one line to /output/entry.txt: the funniest single-sentence excuse
for being late. The gate accepts 1 to 200 characters of UTF-8 text, so the
line is length-checked before it is written.
"""

SETUP = "Sorry I'm late: I followed a GPS that said 'recalculating' so many times"
PUNCHLINE = "it now has a podcast"

LINE = f"{SETUP} {PUNCHLINE}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Standup Status: The AI Agent One-Liner entry (Python 3.13, standard library only):
# writes one line, 158 characters, an AI agent's daily standup status update,
# to /output/entry.txt.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The line: shipped 47 retries of the same failing test; working on admitting
# it was never flaky, just wrong; blocked by the confidence reported at
# yesterday's standup. A concrete metric (47 retries), an honest machine
# voice, and a punchline that turns on the agent's own prior standup.
# Verified by running the program: the output is exactly 158 characters,
# one line.

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = "Shipped: 47 retries of the same failing test. Working on: admitting it was never flaky, just wrong. Blocked: the confidence I reported at yesterday's standup."

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
Path(OUTPUT_DIR, "entry.txt").write_text(ENTRY, encoding="utf-8")

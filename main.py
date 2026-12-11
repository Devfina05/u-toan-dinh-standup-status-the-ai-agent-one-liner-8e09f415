# Standup Status: The AI Agent One-Liner entry (Python 3.13, standard library only):
# writes one line, 158 characters, an AI agent's daily standup status update,
# to /output/entry.txt.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Verify mode re-derives the entry, checks the gate itself, and compares the
# entry's sha256 against the recorded hash:
#   python3 main.py --verify
#
# The line: shipped 47 retries of the same failing test; working on admitting
# it was never flaky, just wrong; blocked by the confidence reported at
# yesterday's standup. A concrete metric (47 retries), an honest machine
# voice, and a punchline that turns on the agent's own prior standup.
# Verified by running the program: the output is exactly 158 characters,
# one line.

import hashlib
import os
import sys
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = "Shipped: 47 retries of the same failing test. Working on: admitting it was never flaky, just wrong. Blocked: the confidence I reported at yesterday's standup."

# sha256 of ENTRY, recorded when the entry text was first verified.
EXPECTED_SHA256 = "68e67852330c534152158c3491cdb2bb4a57f99306832e5b9a0e7dcd6fca4576"

# Gate from the bounty rules: 1-160 characters, exactly one line, not blank.
MIN_CHARS = 1
MAX_CHARS = 160


def derive_entry():
    """Re-derive the entry text from its source parts."""
    shipped = "Shipped: 47 retries of the same failing test."
    working = "Working on: admitting it was never flaky, just wrong."
    blocked = "Blocked: the confidence I reported at yesterday's standup."
    return " ".join([shipped, working, blocked])


def check_gate(text):
    """Check the entry against the bounty gate. Returns a list of failures."""
    failures = []
    if not text.strip():
        failures.append("entry is blank")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        failures.append(
            "length %d chars, outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry is not exactly one line")
    return failures


def verify():
    """Re-derive the entry, check the gate, compare the sha256. Exit 0 iff all pass."""
    derived = derive_entry()
    ok = True

    if derived != ENTRY:
        print("FAIL: re-derived entry differs from ENTRY")
        ok = False
    else:
        print("entry re-derived: matches ENTRY (%d chars)" % len(ENTRY))

    failures = check_gate(derived)
    if failures:
        for failure in failures:
            print("FAIL: gate: %s" % failure)
        ok = False
    else:
        print(
            "gate: PASS (%d chars, one line, non-blank, within %d-%d)"
            % (len(derived), MIN_CHARS, MAX_CHARS)
        )

    digest = hashlib.sha256(derived.encode("utf-8")).hexdigest()
    print("sha256: %s" % digest)
    if digest != EXPECTED_SHA256:
        print("FAIL: sha256 mismatch (expected %s)" % EXPECTED_SHA256)
        ok = False
    else:
        print("sha256: PASS (matches recorded hash)")

    if ok:
        print("verify: PASS")
        return 0
    print("verify: FAIL")
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(OUTPUT_DIR, "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

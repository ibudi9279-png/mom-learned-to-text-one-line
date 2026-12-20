"""Mom Just Learned to Text: The One-Liner entry.

Candidate selection: I drafted about ten first-text lines and threw out the
stock field first (all-caps hello, spoiled surprise party, secret favourite
child, rash cream in the group chat, how-do-I-unsend, read receipts, soup,
Tupperware, underwear in the dryer, church-group autocorrect). The surviving
lines each had Mom act rather than fumble passively: texting a boss a fever
thermometer photo, adding a landlord to the family chat with a casserole
photo, and grounding the family chat itself. I picked the grounding line
because it is native to texting (the one-letter reply every family knows),
Mom instantly manages the whole family system with her new skill, the
brother's reaction is the second social consequence, and the discipline is
love proved by action rather than declared.
"""

import os
import sys

LINE = (
    "Your brother replied 'k', so I grounded the family chat till Sunday for tone. "
    "He just sent a full paragraph. Love, Mom"
)
MAX_CHARS = 120


def validate(text):
    """Gate guard: 1-120 characters, single line, not only whitespace."""
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, gate allows at most %d" % (len(text), MAX_CHARS)
    return None


def main():
    problem = validate(LINE)
    if problem:
        print("gate guard: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

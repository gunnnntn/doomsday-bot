#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes exactly one text to /output/entry.txt: one end-of-the-world date
plus one short funny reason, in a single line.

JUDGE CRITERIA ORDER (RULES.txt — criterion #1 first, then funniness):
  (1) names an end-of-the-world date AND a short funny reason in one line;
  (2) the reason is genuinely funny and surprising, not the obvious pun;
  (3) the day fits the joke — day and reason read as one idea;
  (4) invention: a fresh scenario / unlikely cause / twist;
  (5) tight and readable in a single line.

FINAL ENTRY (106 chars):
  "April 1, 2031: the world ends when the universe admits gravity was an
  April Fools' prank and turns it off."
Why it wins the criteria: April Fools' Day IS the joke's day (criterion #3
— the date and the reason are one idea, not two halves); the twist that
gravity itself was the prank is a fresh, unlikely cause (criterion #4) with
a surprise landing instead of the obvious asteroid/AI/zombie pun
(criterion #2); one punchline, no second twist stacked (ONE-LINER-STANDARD
§2 rule 4); concrete scene (the universe confesses and switches gravity
off) rather than an abstract beat (rule 2); not the first cliche answer
(L-015 — asteroid, robots, zombies, 2012 all rejected, see strategy-used.md).

LESSONS APPLIED: L-001, L-002, L-003, L-013, L-015, L-018, L-023, L-024,
L-027, L-030, L-032, L-033, L-034.
OUTPUT RULE (F-017 / F-022): write to /output/entry.txt ABSOLUTE first;
fallback to a local file beside this script ONLY if /output does not exist.
NEVER resolve the output path via MAKEFUN_BOT_DIR (the grader sets it to
the read-only /bot). NEVER chmod, delete or recreate /output itself; only
chmod the entry.txt file to 0644.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "April 1, 2031: the world ends when the universe admits gravity was "
    "an April Fools' prank and turns it off."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# Judge criterion #1 enforced in code: the entry must name a calendar
# date (month name + day + 4-digit year), not just a vague "one day".
DATE_RE = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|"
    r"October|November|December) \d{1,2}, \d{4}\b"
)


def validate_entry(text):
    """Gate (RULES.txt): UTF-8 text, 1-200 chars, not whitespace only,
    exactly one line."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or whitespace only")
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} out of 1-200 range")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    if not DATE_RE.search(text):
        raise SystemExit(
            "entry must name a calendar date (Month D, YYYY) — judge "
            "criterion #1"
        )


def resolve_output_path():
    """Absolute /output/entry.txt when /output exists, else local fallback.

    Deliberately ignores MAKEFUN_BOT_DIR entirely (F-022): the grader sets
    it to /bot, which is read-only.
    """
    if os.path.isdir(OUTPUT_DIR):
        return os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), OUTPUT_NAME)


def main():
    text = ENTRY_TEXT
    validate_entry(text)
    encoded = text.encode("utf-8")

    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # chmod ONLY the file itself, never the /output directory (F-017).
    os.chmod(path, 0o644)
    # Read-back verification: re-read the file from disk and require it to
    # hold exactly the intended text, so a silent partial/truncated write
    # fails loudly here instead of shipping a corrupted entry to the grader.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit(
            f"read-back mismatch in {path}: intended {len(text)} chars, "
            f"file holds {len(written)} chars"
        )
    print(f"wrote {len(encoded)} bytes, {len(text)} chars -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

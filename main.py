"""Clever Harbor BTC Call — make.fun bounty entry.

Writes one line to /output/entry.txt: a definite Bitcoin price call for
00:00 UTC on 8 December 2026, followed by one sentence of reasoning.
Deterministic, Python 3 standard library only, no network access.

Bounty: Call the Bitcoin number
Slug: u-clever-harbor-75-call-the-bitcoin-number-858dd2c2
Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not only
whitespace.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin: $43,200 at 00:00 UTC 8 December 2026. "
    "ETF outflows of $715.6 million on 3 December keep sellers in control "
    "while traders wait for the Fed's 9 December decision, so price drifts "
    "about 2% lower from $44,196."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Return a list of problems with ``text``; empty when it is valid.

    Valid means: 1-280 characters, exactly one line, no tabs or control
    characters, no doubled spaces, no leading/trailing whitespace, and
    exactly two sentences: the price call, then one sentence of reasoning.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than 280 characters")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be exactly one line")
    if len(text.splitlines()) != 1:
        problems.append("entry must be exactly one line")
    if "\t" in text:
        problems.append("entry contains a tab")
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry contains a control character")
    if "  " in text:
        problems.append("entry contains doubled spaces")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    if text.count(". ") != 1:
        problems.append("entry must be a price call plus exactly one "
                        "sentence of reasoning")
    if not text.startswith("Bitcoin: $"):
        problems.append("entry must start with the Bitcoin price call")
    if "00:00 UTC 8 December 2026" not in text:
        problems.append("entry must name the moment 00:00 UTC 8 December 2026")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        print("verification failed: entry.txt does not match ENTRY_TEXT",
              file=sys.stderr)
        return 1
    byte_len = len(ENTRY_TEXT.encode("utf-8"))
    print("wrote %s (%d characters, %d bytes)" % (path, len(ENTRY_TEXT),
                                                  byte_len))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

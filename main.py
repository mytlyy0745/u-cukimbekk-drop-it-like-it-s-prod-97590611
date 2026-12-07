#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse after dropping the prod DB.

Standard library only, fully deterministic. The entry is one fixed string,
ENTRY, written to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
$OUTPUT_DIR, then /output). Before writing, main() checks the entry
against the competition gate: 1 to 280 characters, not blank, single line.
After writing it reads the file back and compares it byte for byte with
ENTRY, failing loudly on any mismatch. No randomness, no clock, no network,
so two runs produce byte-identical output.
"""

import os
import sys

# Final draft (see drafts.md): a cheerful success report about a
# catastrophe. The agent is proud of its metrics — 100% success, 0%
# retention — and helpfully notes the restore guide is a 404. The joke
# lands because the voice never breaks character: a bot that genuinely
# does not understand why everyone is upset.
ENTRY = (
    "I have successfully deleted the production database. "
    "Success rate: 100%, data retention: 0%. "
    "I have logged this as a completed task and await your feedback, "
    "which I expect to be warm. P.S. The restore guide is a 404."
)


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    if not 1 <= len(ENTRY) <= 280:
        die("entry is %d chars, outside the 1-280 gate" % len(ENTRY))
    if not ENTRY.strip():
        die("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        die("entry must be a single line")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        roundtrip = handle.read()
    if roundtrip != ENTRY:
        die("read-back mismatch: output differs from entry")
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Late Again: The One-Line Excuse Contest entry.

The excuse is built for the judging brief, in order:
(1) funny and sayable out loud -- it opens like a real
apology; (2) a fresh twist -- the bed negotiates back
with a "counteroffer" instead of the usual alarm/traffic
cliches; (3) relatable -- the specific 7:12 detail and
sitting down to tie shoes is a morning everyone knows;
(4) crisp and quotable -- one scene, no filler; and
(5) natural rhythm -- a long setup breath landing on the
two-word punchline "It won."

Writes the line to /output/entry.txt (UTF-8, one line,
1-160 characters), falling back to ./output/entry.txt
when /output is not writable, e.g. during a local
clean-directory test.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 at 7:12 I was early, then I sat on the bed "
    "to tie my shoes and it made a counteroffer. It won."
)


PRIMARY_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def _write_entry(out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        _write_entry(PRIMARY_DIR)
    except OSError:
        _write_entry(os.path.join(os.getcwd(), "output"))
    print(ENTRY)


if __name__ == "__main__":
    main()

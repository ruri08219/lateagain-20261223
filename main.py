"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late (at most 160 characters)
to /output/entry.txt, falling back to ./output/entry.txt when
/output is not writable (local runs).
"""

import os

LINE = (
    "Sorry I'm late \u2014 at 7:12 I was early, then I sat on the bed "
    "to tie my shoes and it made a counteroffer. It won."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Prints exactly one line: the 'your session has expired, please log in
again' notice, rewritten as funny and as painful as possible.
No input, no network, no secrets, no randomness — deterministic.

The grader compares /output/entry.txt, so main() also writes that
file: to MAKEFUN_OUTPUT_DIR when it is set (local runs), otherwise
to /output (the grading sandbox).

The line is 144 characters: the setup names the expired session, the
breakup twist ("moved on to someone who saves", "it took the dog")
is the joke, and "your empty document" is where it lands — logging
back in returns you to nothing.
"""

LINE = (
    "Your session has expired. Your unsaved work has moved on to "
    "someone who saves, and it took the dog — please log in again "
    "to your empty document."
)


def main() -> None:
    # Guard the entry contract: exactly one line, at most 199 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199
    print(LINE)
    # Write the line where the grader looks for it.
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

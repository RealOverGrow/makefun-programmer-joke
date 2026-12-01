"""makefun-programmer-joke: write one original programmer joke to entry.txt.

The bounty asks for the funniest programmer joke in a single line, so
this program keeps exactly one line of output: the joke below, written
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

JOKE = (
    "I asked my code why it crashed and it said: "
    "'I was only following your instructions -- that's the bug.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()

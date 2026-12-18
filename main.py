"""One Line: The Fridge at Midnight — revision 4 of five finalists
from a 14-candidate pool across six premise clusters.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = (
    "At midnight the fridge offered three eras: tonight's rice, "
    "Tuesday's soup, and a sauce jar old enough to have opinions "
    "about rent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

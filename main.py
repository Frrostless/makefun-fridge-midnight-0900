"""One Line: The Fridge at Midnight — revision 5 of five finalists
from a 14-candidate pool across six premise clusters; this is the
champion (negotiation cluster, dialogue twist, fork punchline).

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = (
    "At midnight I told the fridge I was only looking, and the "
    "leftover noodles replied, \"You said that at eleven, and then "
    "you brought a fork.\""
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

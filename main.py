"""One line of advice for someone starting over.

Writes the advice to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13 stdlib only, no network, deterministic.
"""

import os

LINE = "Keep one small promise to yourself today \u2014 send the email, take the walk \u2014 and that kept promise is your fresh start."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

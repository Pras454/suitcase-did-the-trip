"""One Line From Your Suitcase entry: write the suitcase's line.

The gate wants /output/entry.txt as UTF-8 text of 1 to 160
characters, one line, no explanation. The line packs three beats
from the brief into one breath: overpacking for a month, wearing
two shirts, and being left zipped by the door for a week, then
lands the suitcase's verdict on who actually did the trip.
"""

import os

LINE = (
    "You packed for a month, wore two shirts, and left me zipped "
    "by the door for a week \u2014 I did the trip, you did the sitting."
)
DESTINATION = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} characters, outside 1-160")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if LINE != LINE.strip():
        raise SystemExit("line must not carry leading or trailing space")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

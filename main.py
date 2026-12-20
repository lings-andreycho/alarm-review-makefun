"""One-line review of an alarm clock's snooze button.

Writes at most 140 characters to /output/entry.txt, phrased
as the review blurb on the snooze button itself.
"""

import os

LINE = (
    "Five stars: betrays my future self in nine-minute installments, "
    "then acts shocked when we both miss the meeting."
)


def destination():
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, limit is 140")
    if "\n" in LINE:
        raise ValueError("entry must be exactly one line")
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

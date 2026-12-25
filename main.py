"""Alarm clock excuse entry.

Writes one funny line (<=160 characters), in the alarm clock's own
guilty voice, to /output/entry.txt.
"""

import os

LINE = (
    "In my defense, you threw me across the room yesterday — "
    "I rang at 6:30 sharp, still face-down under your bed, "
    "apologizing into the carpet."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

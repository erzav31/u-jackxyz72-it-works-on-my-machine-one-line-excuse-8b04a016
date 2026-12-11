"""It Works on My Machine: One Line Excuse.

Writes one line (133 characters) to /output/entry.txt: the excuse that
comes right after "it works on my machine" when it clearly does not work
anywhere else.
"""

import os

ENTRY = (
    "My laptop's cache still had the 47-minute-old build, so it passed "
    "every test at 3 a.m. while the demo died in front of 200 investors."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

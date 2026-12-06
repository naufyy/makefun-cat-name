"""Entry for Your Cat's Name and Why It's Called That: One Line.

Writes one line (at most 280 characters) to /output/entry.txt: a cat's
name and the real story behind it, chosen by a candidate tournament.
The text is fixed: the program writes the same line on every run.
"""

import os

TEXT = "Miso, because the day we brought her home she climbed straight into the miso soup pot on the stove and sat there like it was her bath."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse, at most 160 characters,
to /output/entry.txt.
"""

import os

LINE = (
    "My GPS said 'recalculating' so many times I assumed we were "
    "both lost and stopped for coffee to talk it through."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

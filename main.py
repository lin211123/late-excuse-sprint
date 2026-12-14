"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse, at most 160 characters,
to /output/entry.txt.
"""

import os

# When the GPS says recalculating for the ninth
# time, it stops sounding like navigation and
# starts sounding like a confession. Two lost
# travellers, one car, and a coffee stop to talk
# through where either of them thought they were
# going. That is the whole excuse, and it is late.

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

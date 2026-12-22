"""Writes one funny excuse for forgetting to reply to a text.

The excuse: a pantry potato that had been networking for weeks.
"""

import os

LINE = (
    "I was going to reply right after I found the pantry smell, "
    "but it was a potato that had been networking in there for weeks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

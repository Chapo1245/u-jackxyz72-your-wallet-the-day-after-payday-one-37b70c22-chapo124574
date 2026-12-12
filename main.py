"""One honest wallet line for the day after payday."""

import os

LINE = (
    "Yesterday I was stuffed with payday cash and Venmoed my sister "
    "the $300 I'd owed since March; today I'm guarding $4.17 and a "
    "pharmacy receipt like family heirlooms."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

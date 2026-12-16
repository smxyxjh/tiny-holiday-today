"""Write one tiny invented holiday for today to /output/entry.txt."""

import os

LINE = (
    "Pocket Pebble Day: carry one smooth pebble, tell it one small "
    "worry at lunch, then leave it facing the sunset, worry included."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

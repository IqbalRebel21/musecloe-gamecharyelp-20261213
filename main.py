"""Write one Yelp-style review by a game character rating its player."""

import os

REVIEW = (
    "★★☆☆☆ He reloads every conversation until I agree: today "
    "I've refused his proposal nine times, and somehow we're engaged."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(REVIEW)


if __name__ == "__main__":
    main()

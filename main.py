"""A one-line Yelp review, filed by the character who suffers most."""

from pathlib import Path

REVIEW = "★☆☆☆☆ He looted my entire village, sold my family heirloom for 4 gold, then asked why the shopkeeper 'seems hostile.'"
OUTPUT_FILE = Path("/output/entry.txt")


def deliver(line: str) -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver(REVIEW)

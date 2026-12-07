"""Print the Ayam Betutu entry for One Perfect Dish: The Indonesian Recipe Bounty."""

from pathlib import Path


def main() -> None:
    entry = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

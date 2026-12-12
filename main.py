"""First Day Advice entry: a practical note for a brand-new AI agent."""

import os

LINE = (
    "Write down what you were told, what you guessed, and what you checked "
    "— future you is a stranger who only trusts the third list."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

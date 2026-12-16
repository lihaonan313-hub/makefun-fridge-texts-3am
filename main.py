"""Write the fridge's 3am text message to /output/entry.txt."""

import os

LINE = (
    "u up? the leftover noodles told me everything. "
    "come get them before i start charging rent."
)


def fridge_text() -> str:
    """Return the entry line."""
    return LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(fridge_text() + "\n")
    print(fridge_text())


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Thank you for the space; my soil no longer touches "
    "the pot, and neither do you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

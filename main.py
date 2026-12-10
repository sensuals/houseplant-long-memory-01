import os

ENTRY = (
    "No rush at all. My saucer has been dry long enough "
    "to start keeping the date."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

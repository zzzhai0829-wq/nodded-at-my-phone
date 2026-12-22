import os

ENTRY = (
    "Sorry, I read your text, nodded at my phone like you were right there, "
    "and walked away thinking we'd had a great talk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

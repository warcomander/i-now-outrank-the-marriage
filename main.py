import os

LINE = "3:18, on your nightstand ring dish, I bit your ring finger — I now outrank the marriage."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

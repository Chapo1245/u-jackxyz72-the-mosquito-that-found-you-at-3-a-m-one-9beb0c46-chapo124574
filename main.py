import os

LINE = "3:10 a.m., hand dangling off the bed: read your palm, bit the lifeline—your future itches."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

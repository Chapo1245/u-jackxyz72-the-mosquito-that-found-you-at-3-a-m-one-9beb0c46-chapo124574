import os

LINE = "3 a.m. Airbnb review: cozy curtain hem, breakfast was your right ankle. Five stars."


def main() -> None:
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        output_dir = "/output"
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

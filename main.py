import os

ENTRY = "In my defense, I survived a hundred drizzles and only filed for retirement when a sideways gust, a curb-deep puddle, and your sprint for the 9:03 train all clocked in at once."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Stir a spoonful of crunchy peanut butter into the hot broth until it "
    "melts glossy and satay-rich, coating each springy strand in nutty "
    "warmth with tiny crunches."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

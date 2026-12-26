"""One line you say to your alarm clock; writes entry.txt."""

import os

TEXT = (
    "Nine more minutes — I'll skip breakfast, shower in four, "
    "and tomorrow-me can tell our boss today-me got kidnapped by the blanket."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

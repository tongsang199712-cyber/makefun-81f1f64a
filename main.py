"""Alarm-clock bargaining line, written to the entry file."""

import os

LINE = (
    "Nine minutes, final offer — I'll skip breakfast, shower in four, "
    "and if I'm late, you tell my boss the blanket took hostages."
)


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    write_entry()

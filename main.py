"""Write the alarm-clock bargaining line to the entry file."""

from pathlib import Path

LINE = (
    "Nine more minutes, and tomorrow-me gets up at five, does push-ups, "
    "and apologizes to you personally."
)


def main():
    assert 1 <= len(LINE) <= 160
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()

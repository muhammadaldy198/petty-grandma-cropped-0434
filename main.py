# Writes one petty line to /output/entry.txt.
from pathlib import Path

LINE = "My photo app cropped out Grandma, tagged her chair, then framed it as Memories."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

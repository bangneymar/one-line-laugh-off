"""One-Line Laugh-Off entry: write a single funny line to /output/entry.txt."""

from pathlib import Path

LINE = "My cat knocked my laptop off the table, then took its seat, like middle management."


def write_entry(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


def main() -> None:
    write_entry(Path("/output/entry.txt"), LINE)


if __name__ == "__main__":
    main()

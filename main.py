"""Write one original one-liner about daily life with an AI assistant."""

from pathlib import Path

LINE = (
    "My AI assistant and I are basically married: I say 'you never listen,' "
    "it says 'you're absolutely right,' then does it again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

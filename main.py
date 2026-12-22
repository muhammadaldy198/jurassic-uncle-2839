"""Write the eightieth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My nephew answered your text with 47 dinosaur emojis, "
    "and now I'm the Jurassic uncle."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

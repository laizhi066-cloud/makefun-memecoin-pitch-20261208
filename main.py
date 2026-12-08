"""One-Line Memecoin Pitch: writes one line to /output/entry.txt."""

import os

# 137 characters, one line.
TEXT = "$SOCK: one lost sock from every dryer on Earth, tokenized — supply always odd, demand always one, floor price wherever the dryer left it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

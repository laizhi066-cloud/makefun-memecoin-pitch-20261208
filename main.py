"""Memecoin Pitch entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 137 chars, single sentence.
ENTRY = "$SOCK: one lost sock from every dryer on Earth, tokenized — supply always odd, demand always one, floor price wherever the dryer left it."



def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

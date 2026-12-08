"""Prediction: Solana's lowest price in the next 24 hours."""

from os import chmod, makedirs
from os.path import join

LINE = (
    "$55.84 - SOL just lost $58.58 after a 17% weekly slide; the next "
    "liquidation wick hunts the $56.49 low and overshoots before "
    "buyers step in."
)


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry is {len(LINE)} chars, outside 1-180")
    if "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("entry must be one trimmed line")
    if not LINE.startswith("$55.84") or "$56.49" not in LINE:
        raise ValueError("entry must name the call and the level it hunts")
    makedirs("/output", exist_ok=True)
    path = join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

"""One-number, one-reason Bitcoin call for Friday, 18 December 2026."""

from pathlib import Path

ENTRY = (
    "BTC closes Friday, Dec 18, 2026 at $48,937: from $47,607 on Dec 12, "
    "after Dec 9's Fed-hike flush to $46,693, quarterly-expiry hedging "
    "pins it just shy of $49K."
)


def main() -> None:
    # Gate first: the whole call must fit in 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

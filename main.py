"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes a single sentence (<=160 characters) with an exact BTC/USD close
call for Dec 13 and the catalyst behind it to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "BTC/USD closes down at $44,180 on Dec 13 as stops cascade through "
    "$45,000 after Friday's $45,620 low, into a thin Sunday book with "
    "no spot-ETF bid."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

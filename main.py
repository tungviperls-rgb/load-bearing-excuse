"""Write the one-line load-bearing excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I stripped apostrophes so O'Brien could register 'just for now'; "
    "his contracts, invoices, and login say OBrien, so that regex is his legal name."
)


def main() -> None:
    # Guard the contest gate (1-200 characters) before writing anything,
    # so a future edit to ENTRY can never silently produce an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"ENTRY must be 1-200 characters, got {len(ENTRY)}")
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

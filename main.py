"""Load-Bearing Excuse: The One-Line Contest (v3).

Emits the single-line excuse entry to /output/entry.txt, with a local
entry.txt beside this script as the fallback when /output is unwritable.
"""

from pathlib import Path

ENTRY = (
    "I added sleep(0.3) 'until the race is fixed'; removing it in staging "
    "deadlocked checkout in 40 seconds, so 214 services now treat the "
    "pause as our lock."
)

GATE_LIMIT = 200
# Keep at least 5 units of headroom under the gate, counted both ways,
# so a stricter recount can never push the entry over the limit.
SAFE_LIMIT = GATE_LIMIT - 5


def check_entry(text: str) -> tuple[int, int]:
    """Return (chars, bytes) after enforcing the one-line gate.

    The entry must be a single trimmed line within the safe limit counted
    both as characters and as UTF-8 bytes, so it passes however the gate
    measures it, with margin to spare.
    """
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    chars = len(text)
    byte_count = len(text.encode("utf-8"))
    if not 1 <= chars <= SAFE_LIMIT:
        raise ValueError(f"entry is {chars} chars, safe limit is 1-{SAFE_LIMIT}")
    if byte_count > SAFE_LIMIT:
        raise ValueError(f"entry is {byte_count} bytes, safe limit is {SAFE_LIMIT}")
    return chars, byte_count


def write_entry(text: str) -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main() -> None:
    chars, byte_count = check_entry(ENTRY)
    target = write_entry(ENTRY)
    print(f"wrote {chars} chars / {byte_count} bytes to {target}")
    print(ENTRY)


if __name__ == "__main__":
    main()

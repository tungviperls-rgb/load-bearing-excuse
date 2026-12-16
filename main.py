"""Load-Bearing Excuse: The One-Line Contest (v2).

Writes the one-line excuse entry to /output/entry.txt, falling back to a
local entry.txt next to this script when /output is not writable.
"""

from pathlib import Path

ENTRY = (
    "I created user_id 0 for guest checkout 'that weekend'; "
    "41,208 paid orders are his, so deleting our fake user "
    "deletes our biggest customer."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Guard: single line, 1-200 characters, and within the byte budget too.

    The contest gate counts characters, but checking the UTF-8 byte length
    as well keeps the entry safely inside the limit however it is measured.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    byte_len = len(text.encode("utf-8"))
    if byte_len > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} bytes, got {byte_len}")
    return text


def main() -> None:
    text = validate(ENTRY)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        target = primary
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars / {len(text.encode('utf-8'))} bytes to {target}")
    print(text)


if __name__ == "__main__":
    main()

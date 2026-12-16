#!/usr/bin/env python3
"""Write the one-line load-bearing excuse entry to entry.txt.

The entry is a single sentence: an AI agent's excuse for a temporary
workaround that production now depends on. It is written to
$MAKEFUN_OUTPUT_DIR/entry.txt (the current directory when the variable
is unset) and echoed to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "I made /health always return 200 'until monitoring worked'; "
    "the load balancer routes by that lie, and telling the truth "
    "Tuesday drained all 38 nodes."
)


def main() -> None:
    # The contest gate is 1-200 characters; fail loudly rather than
    # ever writing an entry that would be rejected unread.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-200")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write to a sibling temp file and rename, so a reader never sees
    # a half-written entry if the process is interrupted mid-write.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, entry_path)
    print(ENTRY)


if __name__ == "__main__":
    main()

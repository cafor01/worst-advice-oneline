"""Write the one-line competition entry using only the standard library."""

import os
from pathlib import Path


LINE = (
    "I took Dad's advice and saved $500 writing my own prenup. "
    "My ex got the house; the judge liked my font."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("Entry must contain 1 to 140 characters.")
    if not LINE.strip() or LINE != LINE.strip() or LINE.splitlines() != [LINE]:
        raise ValueError("Entry must be one nonblank line without edge whitespace.")

    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

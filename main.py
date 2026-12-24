"""Write the entry text (124 of 200 characters allowed)."""

import os
from pathlib import Path

ENTRY = "Ho ho ho—in my defense, your handwriting said 'pony' and the elves read 'panini press,' and even I can't un-toast Christmas."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

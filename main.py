"""Santa wrong-gift excuse entry.

Pony misread as panini press is the visual gag, and un-toasting
Christmas is the closer Santa cannot argue his way out of.
"""

import os
from pathlib import Path

EXCUSE = (
    "Ho ho ho—in my defense, your handwriting said 'pony' and the "
    "elves read 'panini press,' and even I can't un-toast Christmas."
)
LIMIT = 200


def render() -> str:
    assert len(EXCUSE) <= LIMIT, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert EXCUSE == EXCUSE.strip()
    return EXCUSE


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()

"""Letter to a future self, written for the make.fun crypto bounty.

The program's only job is to place the letter in entry.txt under
the output directory the runner provides.
"""

import os
from pathlib import Path

LETTER_LINES = [
    "Dear future me,",
    "Remember the night you sent your savings to the wrong network and "
    "watched it confirm — perfect, final, irreversible — to an address "
    "that could not give it back. Crypto kept its promise exactly; you "
    "were the one who had not read it. So whatever number is glowing on "
    "your screen now, slow down. Check the chain. Check the address. "
    "Breathe. The market will still be there in a minute. Coins sent in "
    "a hurry might not.",
    "— past you, still refreshing the explorer",
]


def resolve_target() -> Path:
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


if __name__ == "__main__":
    resolve_target().write_text("\n".join(LETTER_LINES), encoding="utf-8")

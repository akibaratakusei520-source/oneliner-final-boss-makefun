"""Zarathul the Unmade — a one-line entry for make.fun.

The name of the final boss: an invented title for the last encounter
of the game. Zarathul was unmade by the world it tried to rule, and
returned all the more terrible for it — a name that lands hardest
when spoken aloud before the final fight.
"""

import os
from pathlib import Path

LINE = "Zarathul the Unmade"

MAX_CHARS = 60
MAX_WORDS = 3

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"LINE must be at most {MAX_CHARS} characters")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError(f"LINE must be at most {MAX_WORDS} words")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()

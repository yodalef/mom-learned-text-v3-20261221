"""Emit one newly-texting mom message for the contest gate."""

import os
from pathlib import Path

# Her private search and shopping list escaped into the family thread.
mom_text = (
    "how to tell my son I'm proud without crying "
    "eggs milk toilet paper sorry!! that was for google love mom"
)
char_cap = 120


def deliver() -> None:
    if not 1 <= len(mom_text) <= char_cap:
        raise ValueError(f"entry length {len(mom_text)} outside 1..{char_cap}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(mom_text, encoding="utf-8")
    print(len(mom_text))


if __name__ == "__main__":
    deliver()

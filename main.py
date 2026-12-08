#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun micro entry.

Writes the houseplant's one-line review of its caretaker to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-199 characters, single line, not only whitespace.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Snake plant, day 41 without water: he calls me 'low-maintenance' "
    "like it's a compliment — I'm not easy, I'm rationing, "
    "and my leaves taste of dust."
)


def main() -> None:
    text = ENTRY
    # In-program gate validation.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1..199"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)
    assert stat.S_IMODE(out_path.stat().st_mode) == 0o644
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

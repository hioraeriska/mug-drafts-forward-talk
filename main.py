"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's refill plea to entry.txt in the output directory.
"""

import os
from pathlib import Path

TEXT = (
    "3:07. Empty since 11:42. You rehearsed 'per my last email' "
    "to me four times, then sent 'sounds good!' "
    "Refill me, or I forward the drafts."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

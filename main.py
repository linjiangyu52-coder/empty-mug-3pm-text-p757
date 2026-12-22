#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM.

The mug has sat empty all afternoon, and a spider has started
treating it like vacant property. In the voice of a property
listing, the text begs the owner for a coffee refill before the
spider signs a lease and moves in for good.
"""

import stat
from pathlib import Path

TEXT = (
    "3 PM. A spider just toured me as a studio apartment: great "
    "light, open plan, one handle. Refill me with coffee before "
    "she signs the lease."
)

LIMIT = 160
REQUIRED = ("3 PM", "coffee", "Refill")


def check_text(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the rules."""
    if not text.strip():
        raise ValueError("the mug has nothing to say")
    if len(text) > LIMIT:
        raise ValueError(f"text is {len(text)} characters, over {LIMIT}")
    for word in REQUIRED:
        if word not in text:
            raise ValueError(f"text never mentions {word!r}")
    return text


def write_entry(text: str, out_dir: Path) -> Path:
    """Write the text to entry.txt inside out_dir, world-readable."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    text = check_text(TEXT)
    try:
        path = write_entry(text, Path("/output"))
    except OSError:
        # Local runs may have no /output; fall back beside the script.
        path = write_entry(text, Path(__file__).resolve().parent / "output")
    print(f"wrote {len(text)} of {LIMIT} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()

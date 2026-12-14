"""Write one bathroom-mirror note to /output/entry.txt.

The note is deliberately small and domestic: a teasing greeting, two
practical kindnesses for a groggy morning, and a compliment saved for
the last beat so it lands like a punchline instead of a greeting card.
"""

import os
from pathlib import Path


NOTE = (
    "Morning, trouble — coffee's on, keys are in the blue bowl, "
    "and yes, the bedhead is absolutely working for you."
)


def output_path() -> Path:
    """Return the entry file, honouring OUTPUT_DIR for local checks."""
    directory = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    """Validate the one-line gate, then write the note as UTF-8."""
    if not 1 <= len(NOTE) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(NOTE)}")
    if "\n" in NOTE or not NOTE.strip():
        raise ValueError("note must be one non-empty line")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTE + "\n", encoding="utf-8")
    print(NOTE)



if __name__ == "__main__":
    main()

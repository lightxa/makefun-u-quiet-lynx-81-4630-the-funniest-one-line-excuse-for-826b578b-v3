"""Excuse for Forgetting a Birthday.

Candidates considered while drafting:
1. A calendar blamed a software update for hiding the date.
2. A cake was ordered for the wrong month on purpose.
3. The sender framed lateness as mercy about ageing.

Judge reasoning: the third idea wins because it turns an apology
into a shared joke. The delay sounds deliberate, the maths gives
the recipient a small task, and reading glasses land as a visual
punchline that implicates both people instead of only one.
It stays warm rather than cruel, fits in a single line, and
needs no setup beyond a birthday card.
"""

import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday, I was just delaying the moment "
    "you'd do the math and realize we're both old enough to need "
    "reading glasses for the card."
)


def output_directory():
    """Return the directory configured for the generated entry."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(configured)


def ensure_directory(path):
    """Create the output directory when it does not exist yet."""
    if path.exists() and not path.is_dir():
        raise NotADirectoryError(f"Output path is not a directory: {path}")
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_entry(directory):
    """Write the chosen line to entry.txt inside directory."""
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main():
    """Generate the entry file and print the same line."""
    directory = ensure_directory(output_directory())
    write_entry(directory)
    print(LINE)


if __name__ == "__main__":
    main()

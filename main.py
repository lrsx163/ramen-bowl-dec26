"""Charred-Miso Ramen: one-line recipe entry.

Writes the single-sentence recipe to /output/entry.txt.
The trick is charring the miso in a dry pot before any liquid
goes in, which deepens the broth far beyond a plain miso soup.
Tahini then gives the broth body so it clings to the noodles,
and a six-minute egg, corn, and nori finish the bowl. The entry
below is kept verbatim; only the surrounding code was tidied.
"""

import os

ENTRY = (
    "Char 2 Tbsp miso in a dry pot 1 min, add 700ml chicken stock, "
    "ginger, garlic, shiitake; simmer 10 min; whisk in 1 Tbsp tahini, "
    "chili oil; boil 2 fresh ramen nests 90 sec; top 6-min egg, corn, nori."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write ENTRY to ``path``, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

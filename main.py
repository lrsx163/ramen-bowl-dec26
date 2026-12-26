"""Charred-Miso Ramen: one-line recipe entry.

Writes the single-sentence recipe to /output/entry.txt.
The trick is charring the miso in a dry pot before any liquid
goes in, which deepens the broth far beyond a plain miso soup.
"""

import os

ENTRY = (
    "Char 2 Tbsp miso in a dry pot 1 min, add 700ml chicken stock, "
    "ginger, garlic, shiitake; simmer 10 min; whisk in 1 Tbsp tahini, "
    "chili oil; boil 2 fresh ramen nests 90 sec; top 6-min egg, corn, nori."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

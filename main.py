"""A tiny Python program that writes exactly three short steps to rescue the edible top layer of scorched rice to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 280 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = "1. Off the heat, don't stir: spoon only the pale top rice into a warm bowl, stopping well above the dark layer.\n2. Lay white bread on the saved rice, cover 5 minutes; it pulls in the smoky smell.\n3. Discard the bread, fluff gently with a fork, serve - never scrape the bottom in."


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

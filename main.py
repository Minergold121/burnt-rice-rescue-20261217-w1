"""Write a three-step burnt-rice rescue to /output/entry.txt.

The text gives exactly three short steps in English to save the edible
top layer of a pot of rice whose bottom has scorched. The competition
gate reads /output/entry.txt and requires UTF-8 text of 1 to 280
characters, so the steps are checked against that cap, and against
stray padding, before anything is written.
"""

import os

TEXT = """1. Off the heat, don't stir: spoon only the pale top rice into a warm bowl, stopping well above the dark layer.
2. Lay white bread on the saved rice, cover 5 minutes; it pulls in the smoky smell.
3. Discard the bread, fluff gently with a fork, serve - never scrape the bottom in."""


def validate(text: str) -> str:
    """Return text unchanged if it fits the gate, else raise."""
    assert text == text.strip(), "entry must carry no padding"
    # Exactly three steps, numbered in order, nothing more.
    assert "\r" not in text and "\t" not in text
    assert [line[:2] for line in text.splitlines()] == ["1.", "2.", "3."]
    assert 1 <= len(text) <= 280, len(text)
    return text


def main() -> None:
    # The grader may run this in a bare sandbox, so create /output first
    # rather than assuming some earlier step already made it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(TEXT))


if __name__ == "__main__":
    main()

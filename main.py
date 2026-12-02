#!/usr/bin/env python3
"""Write the Midnight Honey-Butter Crunch Toast recipe to /output/entry.txt.

Entry for make.fun "The Midnight Toast Recipe Contest"
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226, program/v1).

The brief: one slice of bread, at most four ordinary pantry ingredients,
delicious, inventive, beginner-friendly, ready fast. This recipe uses
salted butter, honey, cinnamon and flaky sea salt — a sweet-salty-crunchy
twist on plain toast, no pan and no special equipment, done in 3 minutes.

The program is fully deterministic: it assembles the same fixed paragraphs
on every run and writes the same bytes to /output/entry.txt.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

TITLE = "Midnight Honey-Butter Crunch Toast"

HOOK = "The toast you reach for at midnight."

INGREDIENTS = (
    "You need: 1 slice of white bread, salted butter, honey, "
    "cinnamon, flaky sea salt."
)

TOAST_STEP = "Toast the bread until golden, crisp at the edges, soft in the middle."

FINISH_STEP = (
    "While it is still hot, spread 1 tablespoon of salted butter until it "
    "melts into the crumb. Drizzle 1 teaspoon of honey in slow zigzags, "
    "dust with a pinch of cinnamon, and finish with a few flakes of "
    "flaky sea salt."
)

CLOSER = (
    "Sweet, salty, warm and crunchy \u2014 ready in 3 minutes, no pan, "
    "no mess. Eat it standing in the kitchen, straight off the board."
)

PARAGRAPHS = (TITLE, HOOK, INGREDIENTS, TOAST_STEP, FINISH_STEP, CLOSER)


def build_recipe() -> str:
    """Join the fixed paragraphs into the entry text."""
    return "\n\n".join(PARAGRAPHS)


def main() -> None:
    text = build_recipe()
    # Sealed gate for this competition: UTF-8 text, 1 to 600 characters,
    # and not only white space.
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"recipe is {len(text)} chars, must be 1-600")
    if not text.strip():
        raise SystemExit("recipe must not be only white space")
    # Fail loudly on any encoding surprise instead of writing partial bytes.
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise SystemExit("round-trip encoding mismatch")
    if text.endswith("\n"):
        raise SystemExit("recipe must not end with a newline")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(encoded)


if __name__ == "__main__":
    main()

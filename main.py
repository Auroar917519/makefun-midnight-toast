"""Entry for make.fun Mini: The Midnight Toast Recipe Contest.

Writes the recipe text to /output/entry.txt.
"""

import os

RECIPE = (
    "Midnight Miso-Honey Toast\n"
    "Ingredients: 1 slice bread, 1 tsp butter, 1 tsp white miso, "
    "1 tsp honey, a pinch of sesame seeds.\n"
    "Method: Toast the bread until golden. Mash butter, miso and honey "
    "into a glossy spread. Slather it on while hot so it melts into every "
    "corner. Scatter sesame seeds. Eat standing in the kitchen, lights "
    "off — salty, sweet, buttery, done in 3 minutes."
)


OUTPUT_PATH = "/output/entry.txt"  # recipe is 372 chars, inside the 600-char gate


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

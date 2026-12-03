"""Entry program: writes the contest entry text to /output/entry.txt."""
import os

ENTRY = 'Midnight Miso-Honey Toast\nIngredients: 1 slice bread, 1 tsp butter, 1 tsp white miso, 1 tsp honey, a pinch of sesame seeds.\nMethod: Toast the bread until golden. Mash butter, miso and honey into a glossy spread. Slather it on while hot so it melts into every corner. Scatter sesame seeds. Eat standing in the kitchen, lights off — salty, sweet, buttery, done in 3 minutes.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

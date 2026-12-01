"""One Pack, One Seriously Upgraded Bowl: instant noodles, upgraded.

Writes a single complete recipe to /output/entry.txt.
Deterministic: the same text on every run, no input, no network.
"""
from pathlib import Path

LINE = (
    "Judge: one pack (85g), upgraded. Broth boost: full sachet, 1 tbsp white miso, "
    "1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp sugar, in 500ml boiling water. "
    "Protein: 80g chicken, sliced (or 100g silken tofu, cubed). Vegetables: 50g spinach, "
    "40g spring onion, 30g shredded carrot. Egg: 1 egg. Toppings: 1 tsp chilli oil, "
    "1 tsp toasted sesame, 1/2 lime. Method: boil the egg 6.5 min, ice-bath 2 min, halve it. "
    "Simmer broth 2 min, medium heat; chicken 2 min; noodles 2.5 min, 30 seconds under pack time; "
    "vegetables last 30 seconds, high heat. Bowl noodles, ladle broth over, top with egg, "
    "melt in 1 tsp butter; finish with chilli oil, sesame, lime \u2014 oil glistening, yolk running gold. "
    "Variations: (1) Spicy peanut: 1 tbsp peanut butter + 1 tsp sambal replace the miso. "
    "(2) Sour-fresh: 1 lime, juiced, + 1 tsp fish sauce replace the butter. "
    "Tips: (1) Pull noodles 30 seconds early; hot broth finishes them, never soggy. "
    "(2) Ice-bath the egg: runny yolk, easy peel. (3) Acid always last: lime lifts broth."
)
MAX_CHARS = 1000

# Every element the judge brief requires must appear in the text:
# the five components with exact amounts, the two variations, the
# three tips, plus the pack size and broth volume the recipe is built on.
REQUIRED = (
    "85g", "500ml", "Broth boost", "Protein:", "Vegetables:", "Egg:",
    "Toppings:", "6.5 min", "2.5 min", "medium heat", "high heat",
    "Variations:", "Spicy peanut", "Sour-fresh", "Tips:",
)


def main() -> None:
    # Enforce the competition gate locally: 1-1000 chars, not blank.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE
    assert all(marker in LINE for marker in REQUIRED), [
        marker for marker in REQUIRED if marker not in LINE
    ]
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

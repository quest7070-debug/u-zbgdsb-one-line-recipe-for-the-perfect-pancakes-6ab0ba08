"""One-line recipe for the perfect pancakes (<=200 chars, one sentence).

Angle: every required element is concrete (2 cups flour to 1.5 cups
buttermilk, baking powder plus soda against the buttermilk's acid,
10-minute rest, medium-low heat, bubbles that pop and stay open),
and the memorable trick is a tablespoon of mayo for a taller,
tenderer crumb. A two-model panel ranked this line first over
grated-frozen-butter, whipped-whites, and ratio-notation variants.
"""

import os

LINE = (
    "Mix 2 cups flour, 1.5 cups buttermilk, 2 tsp baking powder, "
    "1/2 tsp soda, 2 eggs, salt, sugar, 1 tbsp mayo (taller, "
    "tenderer crumb), rest 10 min, fry medium-low, flip when "
    "bubbles pop and stay open."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Cold brew concentrate recipe writer.

Writes one short home cold brew concentrate recipe to /output/entry.txt.
The recipe is a fixed, deterministic string: exact grams of coffee and
water, a grind cue, a steep time, a dilution ratio, and one pro secret
that keeps the cup free of bitterness.
"""

import os

RECIPE = (
    "Mix 100g coarse coffee (like raw sugar) with 800g water in a jar. "
    "Steep 16 hours, strain twice. "
    "Dilute 1:1 with water. "
    "Secret: toss the last cloudy drips; they hold bitterness."
)


def main() -> None:
    # The gate allows 1 to 180 characters of UTF-8 text; refuse to write
    # anything outside it rather than submitting an invalid entry.
    if not 1 <= len(RECIPE) <= 180:
        raise ValueError(
            "recipe must be 1-180 characters, got %d" % len(RECIPE)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

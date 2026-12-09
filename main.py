"""Instant noodle upgrade — V1 draft.

Candidate drafts considered:
1. "Add a soft-boiled egg and spring onions."
   Critique: the answer everyone gives; fine, but zero surprise.
2. "Stir in peanut butter and sriracha for a satay-style sauce."
   Critique: tasty and cheap, but can turn gluey and muddy the seasoning.
3. "Top with leftover roast chicken and frozen peas."
   Critique: practical fridge-clearing, not a genius upgrade.
4. "Fry the seasoning in fat instead of boiling it in water."
   Critique: this is the real restaurant trick — blooming spices in hot
   fat wakes up flavour the packet already has. Needs vivid detail and
   one crowning element to feel like a feast, within 180 characters.

V1 used draft 4 plainly ("fry... toss... add a boiled egg") — correct
technique, zero appetite. The final keeps the single upgrade (blooming
the seasoning in fat) but adds the sensory verbs a chef-judge rewards:
sizzling garlic-chili butter, starchy water for a glossy emulsion, and
a jammy egg instead of a boiled one. Still one sentence, still pantry
ingredients, still under 180 characters.
"""

import os

LINE = (
    "Bloom the seasoning in sizzling garlic-chili butter, toss in the "
    "drained noodles with a splash of their starchy water until glossy, "
    "then top with a jammy egg."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

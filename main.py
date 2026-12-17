import os

ENTRY = """CRISPY TUNA-LEMON SPAGHETTI (1 bowl, 12 min)
Pantry: 90g spaghetti; 1x145g tuna in oil (keep oil); 2 garlic cloves, sliced (or 1/2 tsp powder); 1/2 tsp chili flakes; 1.5 tbsp bottled lemon; 3 tbsp crumbs/crushed crackers; 1 tsp dried parsley; black pepper.
1) Boil spaghetti in 1.5L water + 1 tbsp (15g) salt, 1 min less than packet (~8 min). Save 180ml pasta water.
2) Medium heat, pan: half tuna oil. Toast crumbs 2-3 min, stir, till gold; tip out. Low heat, rest of oil: garlic + chili 60-90 sec, pale gold, never brown.
3) Tuna, big flakes, 30 sec to warm. Add drained pasta, 1 tbsp lemon, parsley, pepper, 120ml pasta water.
4) Toss hard over medium heat 60-90 sec till glossy/clinging; splash more water if dry. Off heat, stir in last 0.5 tbsp lemon - cooked lemon goes dull. Taste before salting.
Pro tip: toast crumbs first in tuna oil; add at table, not in pan, so they stay shatter-crisp on silky pasta - poor-man's parmesan."""


def main():
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

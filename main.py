import os

ENTRY = """CRISPY TUNA-LEMON SPAGHETTI (1 bowl, 12 min)
Pantry: 90g dry spaghetti; 1x145g tuna in oil (keep oil); 2 sliced garlic cloves (or 1/2 tsp powder); 1/2 tsp chili flakes; 1.5 tbsp bottled lemon juice; 3 tbsp breadcrumbs/crushed crackers; 1 tsp dried parsley; black pepper.
1) Boil spaghetti in 1.5L water + 1 tbsp (15g) salt, 1 min less than packet (~8 min). Save 180ml pasta water.
2) Wide pan, medium heat: half the tuna oil. Toast crumbs 2-3 min, stirring, till gold; tip out. Low heat, rest of oil: garlic + chili 60-90 sec, pale gold, never brown.
3) Tuna in big flakes, 30 sec to warm. Add drained pasta, lemon, parsley, pepper, 120ml pasta water.
4) Toss hard, medium heat, 60-90 sec till glossy and clinging; splash more water if dry. Taste before salting: tuna + pasta water may do.
Pro tip: crumbs toasted first in tuna oil, added at table not in pan, stay shatter-crisp against silky pasta - poor-man's parmesan, never soggy."""


def main():
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""One Pack, One Seriously Upgraded Bowl — smoky miso butter ramen.

Writes the complete upgraded recipe for one pack of instant noodles to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only,
deterministic, no network.
"""

import os

RECIPE = (
    "SMOKY MISO BUTTER RAMEN\n"
    "Pack: 1 chicken instant noodles (85 g), sachet kept.\n"
    "Broth: 1 tsp miso, 1 tsp butter, 1/2 tsp smoked paprika, 1 tsp soy sauce, "
    "1/2 tsp rice vinegar, 400 ml water.\n"
    "Protein: 1 egg; 60 g roast chicken, sliced.\n"
    "Vegetables: 2 spring onions, sliced; 20 g baby spinach; 1/2 carrot in ribbons.\n"
    "Toppings: 1 tsp sesame, 1 tsp chilli oil, 1 sheet nori, torn.\n"
    "Cook: 1) Boil water; whisk in miso, butter, paprika, soy, vinegar; simmer "
    "1 min, medium heat. 2) Add noodles; cook 2 min, stirring. 3) Stir in "
    "spinach and carrot; cook 30 sec. 4) Crack egg in centre, lid on, low 2 min, "
    "jammy yolk. 5) Rest 1 min; top with chicken, onions, sesame, chilli oil, "
    "nori. Eat at once.\n"
    "Variations: swap chicken for 60 g tinned tuna, drained, plus lemon zest; "
    "or 80 g fried mushrooms with lime, no chicken.\n"
    "Tips: 1) Cook noodles in the boosted broth, not plain water. 2) Keep egg "
    "whole under lid; a broken yolk clouds the broth. 3) Greens last, serve at "
    "once, so noodles stay springy, never soggy."
)

# Every section the judge brief requires must be present in the entry.
REQUIRED_SECTIONS = (
    "Pack:", "Broth:", "Protein:", "Vegetables:", "Toppings:",
    "Cook:", "Variations:", "Tips:",
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    # Read the staging file back and verify the gate before publishing it.
    with open(staging, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == RECIPE, "staging text differs from the recipe"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"
    for section in REQUIRED_SECTIONS:
        assert section in text, f"missing required section: {section}"
    os.replace(staging, path)
    # Final read-back of the published file.
    with open(path, "r", encoding="utf-8") as f:
        published = f.read()
    assert published == RECIPE, "published text differs from the recipe"
    print(f"wrote {path} ({len(published)} chars)")


if __name__ == "__main__":
    main()

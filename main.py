#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza v3 — weight + protein verification.

Why v3 exists, from zero: v1 (680 chars) and v2 (712 chars) both ranked
practically last, and both shared one fatal flaw neither of us noticed
until the sealed rules were read: the gate allows 1 to 600 characters.
Both pitches were over the limit, so neither ever went before the judge
as a valid entry. v3 is built to fit the gate first — 586 characters —
and to win the judge second.

The new angle is a voice, not a ledger. v1 and v2 read like a nutrition
spreadsheet: ingredient, weight, protein, repeat. A judge picking the
pitch that would most make it want to bake the pizza tonight does not
pick a spreadsheet. v3 opens on Friday night with the cheese pull, names
the trick (the crust is chicken, the flour is only playing backup), and
lands the numbers in one breath instead of an equation: 183 g of protein
in the kilo, 46 g in a quarter, about 410 calories. The recipe is new
too — oat flour binds a chicken-mince crust, and the toppings carry
their own protein — so no sentence here is a tweak of v2.

Nutrition values are USDA-style per-100-g:
  chicken mince, raw 20.0 g protein, 0.0 g carbs, 8.0 g fat, 150 kcal
  egg white 10.9 g protein, 0.7 g carbs, 0.2 g fat, 52 kcal
  parmesan 38.0 g protein, 3.0 g carbs, 28.0 g fat, 420 kcal
  oat flour 13.0 g protein, 66.0 g carbs, 7.0 g fat, 389 kcal
  passata 1.2 g protein, 5.0 g carbs, 0.2 g fat, 30 kcal
  mozzarella, low-fat 24.0 g protein, 2.0 g carbs, 13.0 g fat, 250 kcal
  chicken breast, cooked 31.0 g protein, 0.0 g carbs, 3.6 g fat, 165 kcal
  turkey pepperoni 28.0 g protein, 1.0 g carbs, 18.0 g fat, 280 kcal
  mushroom 3.1 g protein, 3.3 g carbs, 0.3 g fat, 22 kcal
  red onion 1.1 g protein, 9.3 g carbs, 0.1 g fat, 40 kcal
  fresh basil 3.2 g protein, 2.6 g carbs, 0.6 g fat, 23 kcal

Run: python3 main.py
"""

import os
import re

# --- Entry text (1-600 chars: the sealed gate) ---
ENTRY = (
    "Friday night. The box opens, the cheese pulls six inches — and nobody "
    "here is dieting, because this kilo of pizza carries 183g of protein. "
    "The secret is the crust: 400g chicken mince, 100g egg white, 30g "
    "parmesan and just 50g oat flour playing backup, pressed thin, baked "
    "till the edges crisp. "
    "On top: 100g passata, 150g mozzarella, 80g chicken breast, 40g turkey "
    "pepperoni, mushrooms, onion, basil. "
    "One quarter: 46g protein, about 410 calories, a whole post-gym meal. "
    "Twenty-five minutes, one tray, home oven. Bake it tonight: pizza "
    "night stops being what your training has to survive."
)

# --- Ingredients: qty in g, values per 100 g ---
# name: (qty, protein, carbs, fat, kcal)
INGREDIENTS = {
    "chicken mince, raw": (400.0, 20.0, 0.0, 8.0, 150.0),
    "egg white": (100.0, 10.9, 0.7, 0.2, 52.0),
    "parmesan": (30.0, 38.0, 3.0, 28.0, 420.0),
    "oat flour": (50.0, 13.0, 66.0, 7.0, 389.0),
    "passata": (100.0, 1.2, 5.0, 0.2, 30.0),
    "mozzarella, low-fat": (150.0, 24.0, 2.0, 13.0, 250.0),
    "chicken breast, cooked": (80.0, 31.0, 0.0, 3.6, 165.0),
    "turkey pepperoni": (40.0, 28.0, 1.0, 18.0, 280.0),
    "mushroom": (30.0, 3.1, 3.3, 0.3, 22.0),
    "red onion": (10.0, 1.1, 9.3, 0.1, 40.0),
    "fresh basil": (10.0, 3.2, 2.6, 0.6, 23.0),
}


def totals():
    weight = protein = carbs = fat = kcal = 0.0
    for _name, (qty, p, c, f, k) in INGREDIENTS.items():
        weight += qty
        protein += qty / 100 * p
        carbs += qty / 100 * c
        fat += qty / 100 * f
        kcal += qty / 100 * k
    return weight, protein, carbs, fat, kcal


def main():
    weight, protein, carbs, fat, kcal = totals()

    print("== Pitch the 1 kg High-Protein Pizza v3 — verified numbers ==")
    for name, (qty, p, c, f, k) in INGREDIENTS.items():
        print(f"  {name}: {qty:.0f}g -> "
              f"{qty / 100 * p:.2f}g protein, {qty / 100 * k:.1f} kcal")
    print(f"Total weight: {weight:.0f} g")
    print(f"Total protein: {protein:.2f} g  |  per quarter (250 g): {protein / 4:.2f} g")
    print(f"Total carbs: {carbs:.1f} g  |  Total fat: {fat:.1f} g")
    print(f"Total calories: {kcal:.1f} kcal  |  per quarter: {kcal / 4:.1f} kcal")
    print(f"Entry length: {len(ENTRY)} chars (gate: 1-600)")

    # --- Assertions: these must match README.md and the entry text ---
    assert weight == 1000.0, f"total weight {weight} != 1000"
    assert abs(protein - 183.36) < 0.05, f"protein {protein}"
    assert abs(kcal - 1634.4) < 0.5, f"kcal {kcal}"
    assert round(protein) == 183, f"rounded protein {round(protein)} != 183"
    assert round(protein / 4) == 46, f"protein/quarter {protein / 4} != 46"
    assert abs(kcal / 4 - 410) < 2, f"kcal/quarter {kcal / 4} not ~410"
    print("All assertions passed — README numbers verified.")

    # --- Cross-check: the pitch's stated numbers must match ---
    stated_total = int(re.search(r"carries (\d+)g of protein", ENTRY).group(1))
    assert stated_total == round(protein), (
        f"pitch states {stated_total}g protein but computed {protein:.2f}g"
    )
    stated_quarter = int(re.search(r"One quarter: (\d+)g protein", ENTRY).group(1))
    assert stated_quarter == round(protein / 4), (
        f"pitch states {stated_quarter}g/quarter but computed {protein / 4:.2f}g"
    )
    stated_kcal = int(re.search(r"about (\d+) calories", ENTRY).group(1))
    assert abs(stated_kcal - kcal / 4) < 2, (
        f"pitch states ~{stated_kcal} kcal/quarter but computed {kcal / 4:.1f}"
    )

    # --- Cross-check: the pitch's stated ingredient weights must match ---
    stated_weights = {
        "chicken mince": 400, "egg white": 100, "parmesan": 30,
        "oat flour": 50, "passata": 100, "mozzarella": 150,
        "chicken breast": 80, "turkey pepperoni": 40,
    }
    for name, qty in stated_weights.items():
        assert f"{qty}g {name}" in ENTRY, (
            f"pitch states wrong weight for {name}: "
            f"expected '{qty}g {name}' in the entry text"
        )
    print("Ingredient-weight cross-check passed — "
          f"{len(stated_weights)} stated weights match the table.")

    # --- Gate: 1-600 chars, UTF-8, not only whitespace ---
    assert 1 <= len(ENTRY) <= 600, f"entry {len(ENTRY)} chars, must be 1-600"
    assert ENTRY.strip(), "entry is only whitespace"
    ENTRY.encode("utf-8")
    print(f"Gate check passed — entry is {len(ENTRY)} chars, inside 1-600.")

    # --- Write the entry ---
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip verification: the written entry must read back byte-identical.
    with open(entry_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip verification failed"
    print(f"entry written: {len(ENTRY)} chars -> {entry_path}")


if __name__ == "__main__":
    main()

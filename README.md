# Pitch the 1 kg High-Protein Pizza — v3

**Friday night. The box opens, the cheese pulls six inches — and nobody
here is dieting, because this kilo of pizza carries 183g of protein.**

## Why v3, from zero

v1 ranked 1863/1870 and v2 ranked 2568/2571 — practically last, twice.
Both shared one fatal flaw nobody noticed until the sealed rules were
read: the gate allows **1 to 600 characters**, and v1 was 680, v2 was
712. Neither pitch ever went before the judge as a valid entry. v3 is
built to fit the gate first (586 characters) and to win the judge
second.

The angle is new as well. v1 and v2 read like a nutrition spreadsheet —
ingredient, weight, protein, repeat. A judge picking the pitch that
would most make it want to bake the pizza tonight does not pick a
spreadsheet. v3 opens on Friday night with the cheese pull, names the
trick (the crust is chicken, the flour is only playing backup), and
lands the numbers in one breath instead of an equation. The recipe is
new too: oat flour binds a chicken-mince crust, and the toppings carry
their own protein.

## What goes in (exactly 1,000 g)

| Layer | Ingredient | Amount | Protein |
| --- | --- | --- | --- |
| Crust | Chicken mince, raw | 400 g | 80.0 g |
| Crust | Egg white | 100 g | 10.9 g |
| Crust | Parmesan | 30 g | 11.4 g |
| Crust | Oat flour | 50 g | 6.5 g |
| Sauce | Passata | 100 g | 1.2 g |
| Cheese | Mozzarella, low-fat | 150 g | 36.0 g |
| Topping | Chicken breast, cooked | 80 g | 24.8 g |
| Topping | Turkey pepperoni | 40 g | 11.2 g |
| Topping | Mushroom | 30 g | 0.9 g |
| Topping | Red onion | 10 g | 0.1 g |
| Topping | Fresh basil | 10 g | 0.3 g |
| **Total** | | **1,000 g** | **183.4 g** |

## How a whole kilo still lands a high protein count

There is almost no filler layer. The crust is 400 g of chicken mince
bound with egg white, parmesan and just 50 g of oat flour — the flour is
playing backup, not carrying the pizza. The cheese and the toppings are
protein too: mozzarella 36 g, chicken breast 24.8 g, pepperoni 11.2 g.
One quarter of the tray (250 g) is 46 g of protein at about 410
calories: a whole post-gym meal in one sitting.

## Why it is worth baking

- **It eats like a cheat meal.** A crisp-edged crust you pick up by
  hand, mozzarella that pulls six inches, pepperoni and basil on top —
  nothing about it tastes like diet food.
- **It replaces a shake, not a meal.** One tray covers a whole day's
  post-workout protein in food you actually want to eat.
- **It is fast and ordinary.** Shop-bought ingredients, a home oven,
  one tray to wash. Mix, press thin, bake the crust at 200 C for
  12 minutes, top, bake at 220 C for 8–10 minutes until bubbling.
  Twenty-five minutes from mince to table.

## Run

```sh
python3 main.py
```

Output: the pitch (586 characters, inside the 1–600 gate) in
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).
`main.py` recomputes every number in the pitch from the ingredient
weights and asserts they match, so the pitch never states a number the
recipe cannot back up.

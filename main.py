# Donut Duel: 1kg high-protein donut recipe — writes entry.txt (993 chars).
import os

RECIPE = """1kg High-Protein Donuts — pillowy inside, crisp outside. Makes 30.

Dough: 1000g high-protein flour, 11g instant yeast, 120g sugar, 15g salt, 2 large eggs (100g), 480ml warm milk (35°C), 100g soft butter, 2 tsp vanilla.

Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; rest 15 min to hydrate the flour. Knead 10–12 min until smooth, then knead in butter until glossy. Proof 60–90 min at 27°C until doubled. Divide into 60g pieces, shape rings, proof 30–45 min until puffy — a poke should spring back slowly.

Fry at 175°C, 60–75 sec a side, 3–4 at a time. Drain on a wire rack.

Toppings: (1) Vanilla glaze — 200g icing sugar, 3 tbsp milk, 1 tsp vanilla. (2) Chocolate ganache — 100ml hot cream over 150g dark chocolate, stir glossy, dip, scatter chopped hazelnuts.

Tips: hold oil at 175°C — cooler soaks in greasy, hotter browns outside raw inside. Never over-proof, or donuts collapse and drink oil. Oil your hands, don't dust flour while kneading, or the crumb turns dense and dry."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()


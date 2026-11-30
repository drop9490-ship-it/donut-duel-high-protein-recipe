# Golden 1 kg protein donuts — running this writes the recipe to entry.txt.
from pathlib import Path

TEXT = """Golden High-Protein Donuts — one kilo batch, shatter-crisp outside and cloud-soft inside. Makes 30.

For the dough, gather 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 2 large eggs (100 g), 480 ml warm milk (35°C), 100 g soft butter and 2 tsp vanilla.

Whisk the flour with the yeast, sugar and salt. Pour in the eggs, warm milk and vanilla, then leave the shaggy dough alone for 15 minutes so the flour can drink. Knead for 10 to 12 minutes until it turns smooth, then work the butter in until the dough looks glossy. Let it rise 60 to 90 minutes at 27°C until it doubles. Cut into 60 g pieces, roll into rings and let them puff for 30 to 45 minutes — a gentle poke should bounce back slowly.

Fry at 175°C for 60 to 75 seconds per side, three or four rings at a time, then lift onto a wire rack to drain.

To finish, pick a topping: (1) vanilla glaze from 200 g icing sugar, 3 tbsp milk and 1 tsp vanilla; (2) chocolate ganache from 100 ml hot cream poured over 150 g dark chocolate, stirred glossy, then a dip and a shower of chopped hazelnuts.

Keep the oil at 175°C — cooler oil soaks in greasy, hotter oil browns the outside while the middle stays raw. Never let the rings over-proof or they collapse and drink oil. Oil your hands instead of dusting flour while you knead, or the crumb turns dense and dry."""

def write_entry():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()

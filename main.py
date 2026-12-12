import os

ENTRY = """Brown-Butter Brioche Donuts, Salted Honey Glaze (12)
Dough: 500g bread flour, 7g instant yeast, 50g sugar, 8g salt, 2 eggs (100g), 240ml milk at 38C, 80g butter browned then cooled to 40C, 1 tsp vanilla.
1. Whisk dry ingredients. Add eggs, milk, vanilla; mix 2 min to a shaggy dough. Rest 10 min.
2. Knead 6 min. Add brown butter a spoonful at a time, kneading 6-8 min more until smooth and passing the windowpane test.
3. Cover; proof 60-75 min at 24-26C until doubled. Chill 30 min to roll cleanly.
4. Roll 1.5cm thick on floured board; cut twelve 8cm rings, 5cm holes. Rest on floured parchment 30-40 min until puffy; a poke should spring back slowly.
5. Heat 1L oil to 175C. Fry 3-4 at a time, 60-75 sec per side, deep golden. Hold oil 170-180C: cooler = greasy, hotter = raw centres. Drain on rack 2 min.
Glaze: whisk 200g icing sugar, 45ml milk, 30g honey, 1/4 tsp salt, 1 tsp vanilla until pourable. Dip warm donuts once; set 10 min. Pillowy, nutty, lightly salted; eat within 4 hours."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

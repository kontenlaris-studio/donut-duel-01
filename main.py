#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe - make.fun entry.

One complete donut recipe built on 1 kg of high-protein flour, judged
pairwise first on how delicious it sounds, then on how clear it is for a
beginner, then on how accurate its measurements are.

The numbers are real, not rounded for show. Baker's percentages against
the 1,000 g of flour: milk 48%, sugar 10%, salt 2%, instant yeast 1.2%,
eggs 10%, butter 9% - a standard enriched dough, so the batch weighs
1,802 g and cuts into 24 rings of about 75 g. Protein, counted per
ingredient: flour 120 g (12 g per 100 g), milk 16.3 g (3.4 g per 100 ml),
eggs 12.5 g (12.5 g per 100 g), butter 0.8 g - 149.6 g per batch, about
6.2 g per donut, stated as approx. 150 g and approx. 6 g in the entry.
Frying at 175 C for 60-90 s a side is the standard window for a 1.5 cm
ring: hot enough to set the crust before oil soaks in, cool enough for
the crumb to cook through.

Variant chosen over three drier drafts: the opening names the eating
experience first (crackly glaze, cloud-soft crumb) because deliciousness
is the judge's first criterion, then the recipe stays terse and numbered
so a beginner can follow it without re-reading.
"""
import os

RECIPE = """PILLOWY 1-KG PROTEIN DONUTS — 24 rings, ≈150 g protein a batch (≈6 g each), crackly glaze, cloud-soft crumb.

DOUGH (1,802 g): 1,000 g high-protein flour • 480 ml warm milk (40°C) • 100 g sugar • 20 g salt • 12 g instant yeast • 2 eggs (100 g) • 90 g soft butter.

1. Whisk flour, yeast, sugar, salt. Pour in milk and eggs; knead 8 min. Knead in butter, 2 min more, until smooth and stretchy.
2. Cover; rise 60–90 min until doubled. Roll 1.5 cm thick; cut 24 rings.
3. Proof 30–45 min until puffy — poke it and it springs back slowly.
4. Fry at 175°C, 60–90 s per side, deep golden. Drain on a wire rack.

GLAZES: Vanilla — 120 g icing sugar, 2 tbsp milk, ½ tsp vanilla. Chocolate — 100 g dark chocolate + 30 g butter, melted.

TIPS: Keep the oil at 175°C — cooler oil turns donuts greasy, hotter oil burns the outside and leaves the middle raw. Never over-proof: flat donuts come from waiting too long. Glaze while warm so it sets thin and shiny; keep airtight and they stay soft for 2 days."""


def main():
    print(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

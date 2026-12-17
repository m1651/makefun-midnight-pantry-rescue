import os

CARD = """MIDNIGHT PEANUT-CHILI NOODLES (8 min, serves 1)
Need: 85g noodles/spaghetti, 1 egg, 80g frozen peas (optional)
Sauce, in eating bowl: 2 Tbsp peanut butter,
1 Tbsp soy, 2 tsp vinegar/lime, 1 tsp sugar,
1 tsp chili crisp/flakes, 1/2 tsp garlic powder.
Ratio 2:1:2/3 peanut:soy:acid per 85g noodles.
1. Boil salted water (1 tsp salt). Noodles 1 min under
packet time; peas in for last 60 sec, till bright.
2. Meanwhile whisk sauce to thick paste. Fry egg in
1 tsp oil over medium 2-3 min: whites set, yolk wobbly.
3. Scoop out 120ml noodle water, then drain. Tip hot
noodles + peas straight onto sauce.
4. Toss 30 sec with 3 Tbsp hot noodle water till glossy
(+1 Tbsp if clumping). Egg on top, pinch salt, more
chili; break yolk through. Flat? +1 tsp acid. Sharp?
Pinch more sugar.
Pro tip: sauce seizes with first spoon of water - don't
flood it. Add spoon by spoon, tossing: the starch turns
it glossy and clinging, never greasy-pooled.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)

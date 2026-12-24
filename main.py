"""
Peanut-Lime Chicken Slaw Bowl — one bowl, five minutes, high protein.

Why this bowl wins the five-minute test:
- The rotisserie chicken is already cooked, so there is no pan to heat,
  no raw meat to handle, and no waiting for anything to reach temperature.
- Shredding it by hand while it is still warm gives ragged edges that
  catch sauce in every fold instead of smooth slices that shed dressing.
- Bagged slaw is the crunch engine: cabbage and carrot arrive pre-cut,
  stay crisp under a thick sauce, and need zero knife work or washing.
- Peanut-lime sauce does three jobs at once — fat for satiety, acid
  for brightness, and a little sweetness that makes the lime sing.
- Crushed peanuts on top are not decoration; they add a second crunch
  layer and reinforce the peanut flavor the sauce only hints at.

Texture is the whole argument here:
- Soft, juicy chicken against raw, snappy slaw.
- Silky sauce coating everything, then dry peanut rubble on top.
- Every bite has contrast, so a small bowl eats like a big meal.

Speed is honest, not marketing:
- Minute one: shred the chicken into the bowl.
- Minute two: dump the slaw over it, no chopping board involved.
- Minute three: whisk peanut butter, lime, soy, and a splash of water.
- Minute four: pour, toss until every strand is glossy.
- Minute five: scatter crushed peanuts and eat straight from the bowl.

Protein math:
- A generous handful of rotisserie chicken breast lands near 35 grams.
- Peanut sauce and crushed peanuts add roughly 5 more grams.
- That puts the bowl at about 40g protein with no cooking at all.
- It tastes like takeout satay night, but the fridge did the work.
- Leftovers, if any survive, keep their crunch for a second bowl later.
- One bowl, one fork, no stove, no sink full of pans afterwards.
"""

import os

ENTRY_TEXT = (
    "Shredded rotisserie chicken under peanut-lime sauce with bagged slaw "
    "and crushed peanuts: crunchy, saucy, takeout energy at home, "
    "40g protein, five minutes flat."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

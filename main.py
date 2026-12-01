"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (one pack) to
/output/entry.txt. Deterministic: the same bytes on every run.
No network, no randomness, no clock. Only creates the output
directory if missing; never deletes it (the grader mounts it).
"""

import os

ENTRY = """MISO-BUTTER BLACK GARLIC RAMEN

Broth boost: 1 tsp white miso, 1 tsp black garlic oil, 10g butter, 1 tsp soy sauce. Protein: 60g chicken thigh. Vegetables: 40g spinach, 30g spring onion, 20g sweetcorn. Egg: 1 egg. Toppings: 1 tsp sesame seeds, 1/2 tsp chilli flakes, 1 lime wedge.

1. Boil 450ml water on high; whisk in seasoning and miso, 30 sec.
2. Medium heat: add chicken, simmer 3 min until white through.
3. Add noodles, cook 2 min, stir once, then spinach and sweetcorn, 1 min more.
4. Crack the egg in, cover, low heat 2 min for a jammy yolk.
5. Off the heat, butter-bloom: swirl in butter and black garlic oil; rest 1 min; serve with spring onion, sesame, chilli, lime on top.

Variations: 60g firm tofu + 1 tsp gochujang instead of chicken and miso; or 50ml milk for 50ml water, creamy.
Tips: (1) Cook noodles in the seasoned broth, never plain water. (2) Butter in off the heat so it enriches, not splits. (3) Eat within 5 min — noodles keep drinking broth."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

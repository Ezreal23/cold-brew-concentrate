"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "Stir 120g coarse coffee (like raw sugar) into 600g cold water (1:5) "
    "in a jar. Cover, steep 14h at room temp. Strain, don't squeeze "
    "grounds. Mix 1 part concentrate + 2 parts water."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

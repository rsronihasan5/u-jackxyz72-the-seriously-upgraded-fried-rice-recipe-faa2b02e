#!/usr/bin/env python3
"""Write the chosen fried rice recipe to <output-dir>/entry.txt.

Usage: python3 main.py [output-dir]
Output dir defaults to $OUTPUT_DIR, else /output. Standard library only.
Deterministic: the same bytes are written on every run.
"""

import os
import sys

ENTRY = """Brown-Butter Miso Fried Rice with Char Siu (serves 2; 2 cups cold day-old rice, loosened)
SAUCE: 1 tbsp white miso, 1 tbsp light soy, 1 tsp mirin, 1 tsp sesame oil, 1/2 tsp sugar, whisked.
PROTEIN: 150g char siu pork, diced. VEG: 100g sweetcorn, 80g peas, 2 spring onions. EGG: 2, beaten. AROMATICS: 3 garlic cloves, 1 tbsp ginger, 1 chilli, minced.
1. Brown 2 tbsp butter on medium, 2 min, till nutty.
2. Scramble egg 60 sec, medium-high; set aside.
3. High heat, 1 tbsp oil; fry aromatics 30 sec.
4. Add pork, corn, peas; fry 2 min till corn chars.
5. Add rice; press flat, fry 2 min undisturbed on high, toss, fry 2 min more.
6. Sauce round the wok edge; toss 1 min. Fold in egg, onions; serve.
VARIATIONS: prawns + lime zest for pork; or smoked tofu + mushrooms, extra miso.
TIPS: (1) Cold day-old rice only - warm rice steams and clumps. (2) Wok screaming hot, one thin layer, so grains fry not steam. (3) Sauce round the edge, never on rice - it sizzles off; grains stay smoky, never soggy."""


def validate_entry(text: str) -> None:
    """Gate the entry before writing: fail loudly if any check fails."""
    checks = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        checks.append(f"UTF-8 encoding failed: {exc}")
    if not (1 <= len(text) <= 1000):
        checks.append(
            f"length check failed: {len(text)} characters, expected 1-1000"
        )
    if not text.strip():
        checks.append("whitespace check failed: entry is empty or only whitespace")
    if checks:
        for problem in checks:
            print(f"ERROR: {problem}", file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    validate_entry(ENTRY)
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

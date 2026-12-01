# Advent of Code 2026

Řešení úloh AoC 2026 v Pythonu 3.15 (uv, `.python-version`). 12 dní, složky `day_01` … `day_12`.

## Struktura dne

- `puzzle.md` – originální anglické zadání (vkládá uživatel).
- `puzzle_cs.md` – český překlad zadání.
- `example.txt` – ukázkový vstup ze zadání, `input.txt` – osobní vstup (gitignore, nepublikovat).
- `solution.py` – `parse` / `part1` / `part2`; spuštění `uv run day_NN/solution.py [example]`.

## Překlad zadání (povinné)

Uživatel neumí dobře anglicky. Kdykoli se objeví nové nebo rozšířené zadání (nový `puzzle.md`,
doplněná část 2, text vložený do chatu), **vždy ho přelož do češtiny** do `puzzle_cs.md` ve složce dne:
- věrný překlad, příběh smí být volnější, ale **zadání úlohy musí být přesné** (čísla, podmínky, okrajové případy);
- ukázkové vstupy nech v bloku kódu beze změny a zkopíruj je i do `example.txt`;
- klíčové pojmy a otázku úlohy zvýrazni, část 2 přidej jako novou sekci `## Úkol (část 2)`;
- nejednoznačná místa vysvětli krátkou poznámkou `> Pozn. k překladu: …`.
- Neřeš úlohu ani nenapovídej postup, pokud o to uživatel nepožádá.

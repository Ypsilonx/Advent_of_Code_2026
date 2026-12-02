"""Advent of Code 2026 – den 2.

Spuštění:  uv run day_02/solution.py            (input.txt)
           uv run day_02/solution.py example    (example.txt)
"""

import sys
from pathlib import Path

COLORS = "roygbv"
"""Pořadí barev kontrolních bodů, které se donekonečna opakuje."""


def parse(text: str) -> str:
    """Vrátí program robota jako řetězec písmen barev."""
    return text.strip()


def step(current: int, target: int) -> int:
    """Vrátí vzdálenost z barvy `current` k nejbližší další barvě `target` (indexy v COLORS).

    Výsledek je vždy 1–6: stejná barva znamená celé kolečko (6), nikdy 0.
    """
    return (target - current - 1) % len(COLORS) + 1


def part1(program: str) -> int:
    """Sečte vzdálenost, kterou robot ujede od červeného bodu podle programu."""
    position = 0
    total = 0
    for color in program:
        target = COLORS.index(color)
        total += step(position, target)
        position = target
    return total


def part2(program: str) -> int:
    """Sečte vzdálenost pro program přeskládaný tak, aby každý krok vedl co nejdál.

    V každém kroku se ze zbývajících písmen vybere to s největší vzdáleností (6, 5, … 1).
    """
    remaining = [program.count(color) for color in COLORS]
    position = 0
    total = 0
    for _ in program:
        # Vzdálenost d vede na barvu (position + d) % 6, zkoušíme od nejdelší.
        for distance in range(len(COLORS), 0, -1):
            target = (position + distance) % len(COLORS)
            if remaining[target]:
                remaining[target] -= 1
                total += distance
                position = target
                break
    return total


def main() -> None:
    """Načte vstup (input.txt, nebo <argument>.txt) vedle skriptu a vypíše výsledky."""
    name = sys.argv[1] if len(sys.argv) > 1 else "input"
    data = parse((Path(__file__).parent / f"{name}.txt").read_text(encoding="utf-8"))
    print("Část 1:", part1(data))
    print("Část 2:", part2(data))


if __name__ == "__main__":
    main()

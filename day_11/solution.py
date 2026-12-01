"""Advent of Code 2026 – den 11.

Spuštění:  uv run day_11/solution.py            (input.txt)
           uv run day_11/solution.py example    (example.txt)
"""

import sys
from pathlib import Path


def parse(text: str) -> list[str]:
    """Převede surový vstup na datovou strukturu pro obě části."""
    return text.strip().splitlines()


def part1(data: list[str]) -> int:
    """Vyřeší první část úlohy."""
    return 0


def part2(data: list[str]) -> int:
    """Vyřeší druhou část úlohy."""
    return 0


def main() -> None:
    """Načte vstup (input.txt, nebo <argument>.txt) vedle skriptu a vypíše výsledky."""
    name = sys.argv[1] if len(sys.argv) > 1 else "input"
    data = parse((Path(__file__).parent / f"{name}.txt").read_text(encoding="utf-8"))
    print("Část 1:", part1(data))
    print("Část 2:", part2(data))


if __name__ == "__main__":
    main()

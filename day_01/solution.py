"""Advent of Code 2026 – den 1.

Spuštění:  uv run day_01/solution.py            (input.txt)
           uv run day_01/solution.py example    (example.txt)
"""

import sys
from pathlib import Path
from collections import Counter


def parse(text: str) -> list[str]:
    """Převede surový vstup na datovou strukturu pro obě části."""
    
    return text.strip().splitlines()


def part1(data: list[str]) -> int:
    """Vyřeší první část úlohy."""
    data_len_items = Counter(data)
    slovnik_dat = dict(data_len_items)
    dat = list(dict(sorted(slovnik_dat.items(), key=lambda x: x[1], reverse=True)).keys())
    return int(dat[0])*int(dat[1])*int(dat[2])

def part2(data: list[str]) -> int:
    """Vyřeší druhou část úlohy."""
    data_len_items = Counter(data)
    slovnik_dat = dict(data_len_items)
    dat = list(dict(sorted(slovnik_dat.items(), key=lambda x: x[1], reverse=False)).keys())
    return int(dat[0])*int(dat[1])*int(dat[2])


def main() -> None:
    """Načte vstup (input.txt, nebo <argument>.txt) vedle skriptu a vypíše výsledky."""
    name = sys.argv[1] if len(sys.argv) > 1 else "input"
    data = parse((Path(__file__).parent / f"{name}.txt").read_text(encoding="utf-8"))
    print("Část 1:", part1(data))
    print("Část 2:", part2(data))


if __name__ == "__main__":
    main()

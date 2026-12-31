"""Chapter 48: Random Graphs and Percolation.

Simulate the Erdos-Renyi random graph G(n, p) across the phase transition
p = c / n (critical point c = 1), measuring the fraction of vertices in
the largest connected component.

Usage:
    python3 codes/chapter_48.py --n 120 --seed 99
"""
from __future__ import annotations

import argparse
import random


def largest_component_frac(n: int, p: float, rng: random.Random) -> float:
    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                ri, rj = find(i), find(j)
                if ri != rj:
                    if size[ri] < size[rj]:
                        ri, rj = rj, ri
                    parent[rj] = ri
                    size[ri] += size[rj]
    return max(size) / n


def main() -> None:
    parser = argparse.ArgumentParser(description="Erdos-Renyi giant component phase transition.")
    parser.add_argument("--n", type=int, default=120)
    parser.add_argument("--seed", type=int, default=99)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    print(f"G({args.n}, c/n) largest component fraction (seed={args.seed}):")
    for c in (0.5, 0.8, 1.0, 1.2, 2.0, 3.0):
        frac = sum(largest_component_frac(args.n, c / args.n, rng) for _ in range(10)) / 10
        print(f"  c={c:.1f}: avg_giant_frac = {frac:.3f}")


if __name__ == "__main__":
    main()

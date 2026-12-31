"""Chapter 34: Computational Topology and Simplicial Complexes.

Construct small simplicial complexes (triangle boundary S^1, filled triangle,
tetrahedron surface S^2), compute their Euler characteristic chi = V - E + F,
and verify that the boundary operator satisfies d^2 = 0 mod 2.

Usage:
    python3 codes/chapter_34.py
"""
from __future__ import annotations

import itertools


def euler_char(simplices: set[tuple[int, ...]]) -> int:
    counts = {0: 0, 1: 0, 2: 0}
    for s in simplices:
        d = len(s) - 1
        counts[d] = counts.get(d, 0) + 1
    return sum(((-1) ** d) * c for d, c in counts.items())


def boundary_mod2(simplex: tuple[int, ...]) -> set[tuple[int, ...]]:
    return {simplex[:i] + simplex[i + 1 :] for i in range(len(simplex))} if len(simplex) > 1 else set()


def main() -> None:
    s1 = {(0,), (1,), (2,), (0, 1), (1, 2), (0, 2)}
    disk = s1 | {(0, 1, 2)}
    s2 = (
        {tuple([i]) for i in range(4)}
        | set(itertools.combinations(range(4), 2))
        | set(itertools.combinations(range(4), 3))
    )
    print(f"Euler characteristic of S^1 (triangle boundary): {euler_char(s1)}")
    print(f"Euler characteristic of D^2 (filled triangle):   {euler_char(disk)}")
    print(f"Euler characteristic of S^2 (tetrahedron bdry):  {euler_char(s2)}")

    # Verify d^2 = 0 mod 2 on a 2-simplex (0, 1, 2)
    d2: set[tuple[int, ...]] = set()
    for edge in boundary_mod2((0, 1, 2)):
        d2 ^= boundary_mod2(edge)
    print(f"d(d((0,1,2))) mod 2 = {d2} (empty => d^2 = 0)")


if __name__ == "__main__":
    main()

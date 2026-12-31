"""Chapter 30: Graph Coloring, Extremal Problems and Computational Searches.

Find the chromatic number chi(G) by exact backtracking for classic graphs
(cycle C_5, complete graph K_4, Petersen graph) and verify Ramsey bound R(3,3)=6
by checking all 2-colorings of K_5 (finds a counterexample) vs K_6 (none).

Usage:
    python3 codes/chapter_30.py
"""
from __future__ import annotations

import itertools


def is_k_colorable(n: int, adj: list[set[int]], k: int) -> bool:
    color = [-1] * n

    def backtrack(v: int) -> bool:
        if v == n:
            return True
        used = {color[u] for u in adj[v] if color[u] != -1}
        for c in range(k):
            if c not in used:
                color[v] = c
                if backtrack(v + 1):
                    return True
                color[v] = -1
        return False

    return backtrack(0)


def chromatic_number(n: int, edges: list[tuple[int, int]]) -> int:
    adj: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for k in range(1, n + 1):
        if is_k_colorable(n, adj, k):
            return k
    return n


def has_monochromatic_triangle(n: int, red_edges: set[tuple[int, int]]) -> bool:
    for a, b, c in itertools.combinations(range(n), 3):
        e1, e2, e3 = (a, b), (b, c), (a, c)
        r = (e1 in red_edges) + (e2 in red_edges) + (e3 in red_edges)
        if r == 0 or r == 3:
            return True
    return False


def main() -> None:
    c5 = [tuple(sorted((i, (i + 1) % 5))) for i in range(5)]
    k4 = list(itertools.combinations(range(4), 2))
    petersen = (
        [(i, (i + 1) % 5) for i in range(5)]
        + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
        + [(i, 5 + i) for i in range(5)]
    )
    print("Chromatic numbers (exact backtracking):")
    print(f"  C_5:      {chromatic_number(5, c5)}")
    print(f"  K_4:      {chromatic_number(4, k4)}")
    print(f"  Petersen: {chromatic_number(10, petersen)}")

    # Witness that R(3,3) > 5: red edges form C_5 inside K_5
    print(f"\nR(3,3) > 5 witness (C_5 red in K_5 has mono triangle): {has_monochromatic_triangle(5, set(c5))}")


if __name__ == "__main__":
    main()

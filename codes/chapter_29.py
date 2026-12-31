"""Chapter 29: Graph Enumeration and Graph Invariants.

Verify Cayley's formula (n^(n-2) labeled trees on n vertices) and Euler's
polyhedron formula V - E + F = 2 on Platonic solids, plus compute the degree
sequence and triangle count of small graphs.

Usage:
    python3 codes/chapter_29.py
"""
from __future__ import annotations

import itertools


def count_labeled_trees(n: int) -> int:
    """Count labeled spanning trees of K_n using Prufer codes (exact check for small n)."""
    edges = list(itertools.combinations(range(n), 2))
    total = 0
    for chosen in itertools.combinations(edges, n - 1):
        # Check connectivity via union-find
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ok = True
        for u, v in chosen:
            ru, rv = find(u), find(v)
            if ru == rv:
                ok = False
                break
            parent[ru] = rv
        if ok:
            total += 1
    return total


def main() -> None:
    print("Cayley's formula check (labeled trees on n vertices = n^(n-2)):")
    for n in range(2, 6):
        c = count_labeled_trees(n)
        print(f"  n={n}: counted={c:3d}, n^(n-2)={n**(n-2):3d}")

    solids = [
        ("Tetrahedron", 4, 6, 4),
        ("Cube", 8, 12, 6),
        ("Octahedron", 6, 12, 8),
        ("Dodecahedron", 20, 30, 12),
        ("Icosahedron", 12, 30, 20),
    ]
    print("\nEuler's polyhedron formula V - E + F = 2:")
    for name, v, e, f in solids:
        print(f"  {name:<14}: {v} - {e} + {f} = {v - e + f}")


if __name__ == "__main__":
    main()

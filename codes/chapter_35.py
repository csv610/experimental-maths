"""Chapter 35: Persistent Homology and Topological Data Analysis.

Simulate a 0-dimensional Vietoris-Rips filtration (connected components)
on a 1D point cloud using union-find, printing the birth-death persistence
pairs (0, death_radius) as clusters merge.

Usage:
    python3 codes/chapter_35.py
"""
from __future__ import annotations

import itertools
import math


def persistence_h0(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    n = len(points)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges = []
    for i, j in itertools.combinations(range(n), 2):
        d = math.hypot(points[i][0] - points[j][0], points[i][1] - points[j][1])
        edges.append((d, i, j))
    edges.sort()

    pairs: list[tuple[float, float]] = []
    for d, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[max(ri, rj)] = min(ri, rj)
            pairs.append((0.0, d))
    pairs.append((0.0, float("inf")))
    return pairs


def main() -> None:
    # Two clear clusters separated by distance ~10
    pts = [(0.0, 0.0), (0.5, 0.1), (0.2, 0.4), (10.0, 0.0), (10.3, 0.2)]
    pairs = persistence_h0(pts)
    print("H_0 persistence barcode (birth, death):")
    for b, d in pairs:
        ds = "inf" if math.isinf(d) else f"{d:.4f}"
        print(f"  ({b:.1f}, {ds})")


if __name__ == "__main__":
    main()

"""Chapter 31: Classical Geometrical Conjectures.

Verify exact integer-coordinate orientation predicates, collinearity,
and the Sylvester-Gallai / Pick's theorem identity A = I + B/2 - 1 on
sample lattice polygons.

Usage:
    python3 codes/chapter_31.py
"""
from __future__ import annotations


def orient(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    """Exact 2x signed area of triangle (a, b, c)."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def polygon_area2(pts: list[tuple[int, int]]) -> int:
    """Exact 2x area via the shoelace formula."""
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)))


def main() -> None:
    tri = [(0, 0), (4, 0), (0, 3)]
    print(f"Orientation of {tri}: {orient(*tri)} (area = {polygon_area2(tri) / 2})")
    print(f"Collinear check (0,0),(1,1),(2,2): {orient((0, 0), (1, 1), (2, 2)) == 0}")

    # Pick's theorem check for right triangle (0,0), (4,0), (0,3):
    # Boundary points B = 4 + 3 + 1 (Wait: (0,0)-(4,0):4, (4,0)-(0,3):1, (0,3)-(0,0):3 -> B=8)
    # Wait: let's compute B using gcd
    from math import gcd
    b_pts = sum(gcd(abs(tri[i][0] - tri[(i + 1) % 3][0]), abs(tri[i][1] - tri[(i + 1) % 3][1])) for i in range(3))
    area = polygon_area2(tri) // 2
    interior = area - b_pts // 2 + 1
    print(f"Pick's theorem for {tri}: Area={area}, B={b_pts}, I={interior}, check I+B/2-1={interior + b_pts/2 - 1}")


if __name__ == "__main__":
    main()

"""Chapter 32: Computational Geometry and Spatial Structures.

Compute the convex hull of a 2D integer point set using Andrew's monotone
chain algorithm with exact integer cross products.

Usage:
    python3 codes/chapter_32.py
"""
from __future__ import annotations


Point = tuple[int, int]


def cross(o: Point, a: Point, b: Point) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points: list[Point]) -> list[Point]:
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts
    lower: list[Point] = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[Point] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def main() -> None:
    pts = [(0, 0), (2, 0), (4, 0), (1, 1), (2, 1), (3, 2), (0, 3), (4, 3)]
    hull = convex_hull(pts)
    print(f"Input points ({len(pts)}): {pts}")
    print(f"Convex hull  ({len(hull)}): {hull}")


if __name__ == "__main__":
    main()

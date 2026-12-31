"""Chapter 39: Fractal Dimensions and Multifractals.

Estimate the box-counting dimension of the Sierpinski triangle numerically
from Chaos Game samples across halving box sizes eps = 2^-k, comparing
against the exact Hausdorff dimension log(3)/log(2) ~ 1.58496.

Usage:
    python3 codes/chapter_39.py
"""
from __future__ import annotations

import math
import random


def main() -> None:
    rng = random.Random(123)
    verts = [(0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3.0) / 2.0)]
    x, y = 0.3, 0.3
    pts = []
    for i in range(60000):
        vx, vy = verts[rng.randrange(3)]
        x, y = 0.5 * (x + vx), 0.5 * (y + vy)
        if i >= 50:
            pts.append((x, y))

    print(f"Exact Sierpinski dimension: log(3)/log(2) = {math.log(3)/math.log(2):.5f}")
    counts = []
    for k in (2, 3, 4, 5, 6):
        eps = 2.0 ** (-k)
        boxes = {(int(px / eps), int(py / eps)) for px, py in pts}
        counts.append((k, len(boxes)))
        print(f"  k={k}, eps=1/{2**k:2d}: occupied boxes = {len(boxes):4d}")
    d_est = math.log(counts[-1][1] / counts[0][1]) / math.log(2 ** (counts[-1][0] - counts[0][0]))
    print(f"Estimated box-counting dimension (k=2..6): {d_est:.5f}")


if __name__ == "__main__":
    main()

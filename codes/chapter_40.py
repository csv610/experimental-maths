"""Chapter 40: Random and Three-Dimensional Fractals.

Simulate a random midpoint-displacement fractal curve in 1D (Brownian bridge)
with a fixed seed and measure its empirical total variation across levels.

Usage:
    python3 codes/chapter_40.py --levels 7 --seed 7
"""
from __future__ import annotations

import argparse
import math
import random


def midpoint_curve(levels: int, seed: int, rough: float = 0.5) -> list[float]:
    rng = random.Random(seed)
    pts = [0.0, 0.0]
    for lv in range(1, levels + 1):
        scale = rough ** lv
        nxt = [pts[0]]
        for i in range(len(pts) - 1):
            mid = 0.5 * (pts[i] + pts[i + 1]) + rng.gauss(0.0, scale)
            nxt.append(mid)
            nxt.append(pts[i + 1])
        pts = nxt
    return pts


def main() -> None:
    parser = argparse.ArgumentParser(description="Random midpoint-displacement fractal.")
    parser.add_argument("--levels", type=int, default=7)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    print(f"Midpoint displacement (seed={args.seed}):")
    for lv in range(1, args.levels + 1):
        pts = midpoint_curve(lv, args.seed)
        tv = sum(abs(b - a) for a, b in zip(pts, pts[1:]))
        print(f"  level={lv}: segments={len(pts)-1:4d}, total_variation={tv:.4f}")


if __name__ == "__main__":
    main()

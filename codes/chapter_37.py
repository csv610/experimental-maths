"""Chapter 37: Iterated Function Systems.

Run the deterministic Chaos Game for the Sierpinski triangle using an
isolated seeded PRNG, reporting the bounding box and occupancy on an
ASCII grid.

Usage:
    python3 codes/chapter_37.py --steps 5000 --seed 42
"""
from __future__ import annotations

import argparse
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="Chaos game for the Sierpinski triangle.")
    parser.add_argument("--steps", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    verts = [(0.0, 0.0), (1.0, 0.0), (0.5, 0.8660254)]
    x, y = 0.25, 0.25
    w, h = 32, 16
    grid = [[" " for _ in range(w)] for _ in range(h)]
    for i in range(args.steps):
        vx, vy = verts[rng.randrange(3)]
        x = 0.5 * (x + vx)
        y = 0.5 * (y + vy)
        if i >= 20:
            col = min(w - 1, int(x * w))
            row = min(h - 1, int((1.0 - y / 0.8660254) * h))
            grid[row][col] = "*"
    occupied = sum(ch == "*" for r in grid for ch in r)
    print(f"Sierpinski chaos game (steps={args.steps}, seed={args.seed}, occupied={occupied}/{w*h}):")
    for r in grid:
        print("".join(r))


if __name__ == "__main__":
    main()

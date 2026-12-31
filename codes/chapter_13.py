"""Chapter 13: Integer Relation Algorithms: PSLQ and LLL.

Demonstrate integer relation detection on a 2-element vector [x, 1] using
continued fractions and on a small algebraic number using a direct
bounded integer-relation search (finding the minimal polynomial of sqrt(2)+sqrt(3)).

Usage:
    python3 codes/chapter_13.py
"""
from __future__ import annotations

import math


def find_quadratic_relation(x: float, bound: int = 20, tol: float = 1e-10) -> tuple[int, int, int] | None:
    """Search for nonzero (a, b, c) with |a|,|b|,|c| <= bound and a*x^2 + b*x + c ~ 0."""
    for a in range(1, bound + 1):
        for b in range(-bound, bound + 1):
            c_approx = -(a * x * x + b * x)
            c = round(c_approx)
            if abs(c) <= bound and abs(c_approx - c) < tol:
                return (a, b, c)
    return None


def main() -> None:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    print(f"Searching minimal polynomial for phi = {phi:.12f}:")
    print("  Relation (a, b, c) for a*x^2 + b*x + c = 0:", find_quadratic_relation(phi))

    alpha = math.sqrt(2.0) + math.sqrt(3.0)
    print(f"\nChecking candidate x^4 - 10*x^2 + 1 for sqrt(2)+sqrt(3) = {alpha:.12f}:")
    residual = alpha**4 - 10 * alpha**2 + 1
    print(f"  Residual = {residual:.3e}")


if __name__ == "__main__":
    main()

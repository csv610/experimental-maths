"""Chapter 18: Infinite Products and Special Functions.

Evaluate the Wallis infinite product for pi/2:
  pi/2 = prod_{k=1}^infty (4k^2) / (4k^2 - 1)
and verify Stirling's approximation for n! on modest n.

Usage:
    python3 codes/chapter_18.py --terms 10000
"""
from __future__ import annotations

import argparse
import math


def wallis_pi(terms: int) -> float:
    prod = 1.0
    for k in range(1, terms + 1):
        fk = 4.0 * k * k
        prod *= fk / (fk - 1.0)
    return 2.0 * prod


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore Wallis product and Stirling's formula.")
    parser.add_argument("--terms", type=int, default=10000)
    args = parser.parse_args()

    w = wallis_pi(args.terms)
    print(f"Wallis product ({args.terms} terms): {w:.10f}  err={abs(w - math.pi):.3e}")
    print("\nStirling's approximation n! ~ sqrt(2*pi*n) * (n/e)^n:")
    for n in (5, 10, 20):
        exact = math.factorial(n)
        stirling = math.sqrt(2.0 * math.pi * n) * ((n / math.e) ** n)
        rel_err = abs(stirling - exact) / exact
        print(f"  n={n:2d}: rel_err={rel_err:.3e}  (1/(12n) = {1/(12*n):.3e})")


if __name__ == "__main__":
    main()

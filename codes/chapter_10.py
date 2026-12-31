"""Chapter 10: Interval Arithmetic and Verified Computation.

Implement exact rational interval arithmetic [lo, hi] using fractions.Fraction
so every operation is rigorously guaranteed to enclose the true real value
with zero rounding error.

Usage:
    python3 codes/chapter_10.py --steps 12
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Interval:
    """Closed interval [lo, hi] with exact rational endpoints."""
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError(f"Invalid interval: {self.lo} > {self.hi}")

    def __add__(self, other: Interval) -> Interval:
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: Interval) -> Interval:
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other: Interval) -> Interval:
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Interval(min(products), max(products))

    def width(self) -> Fraction:
        return self.hi - self.lo

    def contains(self, x: Fraction) -> bool:
        return self.lo <= x <= self.hi


def enclose_sqrt2(steps: int) -> Interval:
    """Rigorous bisection enclosure of sqrt(2) using exact rational intervals."""
    lo = Fraction(1)
    hi = Fraction(2)
    two = Fraction(2)
    for _ in range(steps):
        mid = (lo + hi) / 2
        if mid * mid <= two:
            lo = mid
        else:
            hi = mid
    return Interval(lo, hi)


def main() -> None:
    parser = argparse.ArgumentParser(description="Exact rational interval arithmetic.")
    parser.add_argument("--steps", type=int, default=12, help="Bisection steps (default: 12).")
    args = parser.parse_args()

    iv = enclose_sqrt2(args.steps)
    print(f"After {args.steps} bisection steps:")
    print(f"  sqrt(2) in [{float(iv.lo):.10f}, {float(iv.hi):.10f}]")
    print(f"  Exact width: {iv.width()} (~ {float(iv.width()):.3e})")
    sq = iv * iv
    print(f"  Certified check: 2 in I^2 = {sq.contains(Fraction(2))}")


if __name__ == "__main__":
    main()

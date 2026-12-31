"""Chapter 08: Floating-Point and Arbitrary-Precision Arithmetic.

Demonstrate IEEE-754 binary64 representation artifacts, catastrophic
cancellation, and arbitrary-precision decimal arithmetic with decimal.Decimal.

Usage:
    python3 codes/chapter_08.py --precision 60
"""
from __future__ import annotations

import argparse
from decimal import Decimal, getcontext


def demo_float_quirks() -> None:
    print("1. IEEE-754 binary64 artifacts:")
    print(f"   0.1 + 0.2 == 0.3 -> {0.1 + 0.2 == 0.3}  (actual: {0.1 + 0.2:.20f})")
    print(f"   (1e16 + 1.0) - 1e16 = {(1e16 + 1.0) - 1e16}")


def ramanujan_pi_approx(terms: int, precision: int) -> Decimal:
    """Compute pi to high precision using the Chudnovsky-like / Machin formula."""
    getcontext().prec = precision + 10

    def arctan_inv(q: int) -> Decimal:
        q2 = Decimal(q * q)
        term = Decimal(1) / Decimal(q)
        total = term
        for k in range(1, terms + 1):
            term = -term / q2
            contrib = term / Decimal(2 * k + 1)
            if contrib == 0:
                break
            total += contrib
        return total

    pi = Decimal(16) * arctan_inv(5) - Decimal(4) * arctan_inv(239)
    getcontext().prec = precision
    return +pi


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore floating-point vs arbitrary precision.")
    parser.add_argument("--precision", type=int, default=60, help="Decimal digits (default: 60).")
    args = parser.parse_args()

    demo_float_quirks()
    pi_dec = ramanujan_pi_approx(terms=args.precision, precision=args.precision)
    print(f"\n2. Machin's formula for pi at {args.precision} decimal digits:")
    print(f"   {pi_dec}")


if __name__ == "__main__":
    main()

"""Chapter 11: Mathematical Constants: Pi, e and Beyond.

Compute pi (Machin's formula), e (Taylor series), and the Euler-Mascheroni
constant gamma (via harmonic numbers minus log(n)) to high precision.

Usage:
    python3 codes/chapter_11.py --precision 50
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext


def compute_e(precision: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = precision + 10
        total = Decimal(1)
        term = Decimal(1)
        k = 1
        while True:
            term /= k
            if term == 0:
                break
            total += term
            k += 1
    with localcontext() as ctx:
        ctx.prec = precision
        return +total


def compute_pi_machin(precision: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = precision + 10

        def arctan_inv(q: int) -> Decimal:
            q2 = Decimal(q * q)
            term = Decimal(1) / Decimal(q)
            s = term
            k = 1
            while True:
                term = -term / q2
                c = term / Decimal(2 * k + 1)
                if c == 0:
                    break
                s += c
                k += 1
            return s

        val = Decimal(16) * arctan_inv(5) - Decimal(4) * arctan_inv(239)
    with localcontext() as ctx:
        ctx.prec = precision
        return +val


def compute_gamma_naive(n: int = 100000) -> float:
    import math
    h = sum(1.0 / k for k in range(1, n + 1))
    return h - math.log(n)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute pi, e, and gamma.")
    parser.add_argument("--precision", type=int, default=50)
    args = parser.parse_args()
    print(f"e     ({args.precision} digits): {compute_e(args.precision)}")
    print(f"pi    ({args.precision} digits): {compute_pi_machin(args.precision)}")
    print(f"gamma (n=100000):    {compute_gamma_naive(100000):.10f}  (ref: 0.5772156649)")


if __name__ == "__main__":
    main()

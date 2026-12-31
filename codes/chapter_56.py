"""Chapter 56: The 100-Digit Computational Challenge.

Compute a high-precision numerical value (105 decimal digits) for the
classic root-finding challenge x = cos(x) (Dottie number) using Newton's
method in decimal.Decimal, illustrating quadratic digit doubling:
each iteration roughly doubles the number of correct digits.

Usage:
    python3 codes/chapter_56.py --digits 100
"""
from __future__ import annotations

import argparse
import math
from decimal import Decimal, localcontext


def dec_cos_sin(x: Decimal, prec: int) -> tuple[Decimal, Decimal]:
    """Compute (cos(x), sin(x)) by Taylor series to `prec` decimal digits."""
    with localcontext() as ctx:
        ctx.prec = prec + 10
        cos_s = Decimal(1)
        sin_s = x
        term_c = Decimal(1)
        term_s = x
        x2 = x * x
        k = 1
        while True:
            term_c = -term_c * x2 / Decimal((2 * k - 1) * (2 * k))
            term_s = -term_s * x2 / Decimal((2 * k) * (2 * k + 1))
            if term_c == 0 and term_s == 0:
                break
            cos_s += term_c
            sin_s += term_s
            k += 1
        return cos_s, sin_s


def main() -> None:
    parser = argparse.ArgumentParser(description="100-digit Dottie number via Newton's method.")
    parser.add_argument("--digits", type=int, default=100)
    args = parser.parse_args()

    work_prec = args.digits + 15
    with localcontext() as ctx:
        ctx.prec = work_prec
        x = Decimal("0.74")
        for it in range(1, 7):
            c, s = dec_cos_sin(x, work_prec)
            x = x - (c - x) / (-s - Decimal(1))
        c, _ = dec_cos_sin(x, work_prec)
        res = abs(c - x)
    with localcontext() as ctx:
        ctx.prec = args.digits
        print(f"Dottie number ({args.digits} digits):")
        print(f"  { +x }")
        print(f"  Residual |cos(x) - x| = {res:.3e}")


if __name__ == "__main__":
    main()

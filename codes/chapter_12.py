"""Chapter 12: Continued Fractions and Number Representations.

Compute simple continued fraction expansions and convergents p_k / q_k
for pi, e, and sqrt(2), demonstrating best rational approximations.

Usage:
    python3 codes/chapter_12.py
"""
from __future__ import annotations

import math
from decimal import Decimal, localcontext
from fractions import Fraction


def continued_fraction(x: Decimal, terms: int = 10) -> list[int]:
    """Return the first `terms` partial quotients of a Decimal x."""
    a: list[int] = []
    with localcontext() as ctx:
        ctx.prec = 100
        val = +x
        for _ in range(terms):
            q = int(val)
            a.append(q)
            frac = val - q
            if frac == 0:
                break
            val = Decimal(1) / frac
    return a


def convergents(a: list[int]) -> list[Fraction]:
    """Compute convergents p_k / q_k from partial quotients a."""
    convs: list[Fraction] = []
    p_prev, p_curr = 0, 1
    q_prev, q_curr = 1, 0
    for ak in a:
        p_prev, p_curr = p_curr, ak * p_curr + p_prev
        q_prev, q_curr = q_curr, ak * q_curr + q_prev
        convs.append(Fraction(p_curr, q_curr))
    return convs


def main() -> None:
    pi_d = Decimal("3.14159265358979323846264338327950288419716939937510")
    e_d = Decimal("2.71828182845904523536028747135266249775724709369995")
    with localcontext() as ctx:
        ctx.prec = 100
        s2_d = Decimal(2).sqrt()

    for name, val, ref in [("pi", pi_d, math.pi), ("e", e_d, math.e), ("sqrt(2)", s2_d, math.sqrt(2))]:
        cf = continued_fraction(val, 10)
        print(f"{name}: {cf}")
        if name == "pi":
            print("  First convergents for pi:")
            for c in convergents(cf)[:6]:
                print(f"    {c}  (err={abs(float(c) - ref):.3e})")


if __name__ == "__main__":
    main()

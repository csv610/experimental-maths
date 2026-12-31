"""Chapter 15: BBP Formulas and Digit Extraction.

Implement the Bailey-Borwein-Plouffe (BBP) formula for pi:
  pi = sum_{k=0}^infty (1/16^k) * (4/(8k+1) - 2/(8k+4) - 1/(8k+5) - 1/(8k+6))
and use the modular-exponentiation spigot algorithm to extract individual
hexadecimal digits of pi without computing preceding digits.

Usage:
    python3 codes/chapter_15.py --digits 8
"""
from __future__ import annotations

import argparse
import math


def bbp_sum(d: int, j: int) -> float:
    """Compute fractional part of 16^d * sum_{k=0}^infty 1 / (16^k * (8k + j))."""
    s = 0.0
    for k in range(d + 1):
        r = 8 * k + j
        s = (s + pow(16, d - k, r) / r) % 1.0
    # Tail terms k > d
    t = 0.0
    for k in range(d + 1, d + 20):
        term = (16.0 ** (d - k)) / (8 * k + j)
        if term < 1e-17:
            break
        t += term
    return (s + t) % 1.0


def pi_hex_digit(d: int) -> str:
    """Return the d-th hexadecimal digit of pi after the radix point (0-indexed)."""
    x = (
        4.0 * bbp_sum(d, 1)
        - 2.0 * bbp_sum(d, 4)
        - bbp_sum(d, 5)
        - bbp_sum(d, 6)
    ) % 1.0
    return f"{int(16 * x):X}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract hexadecimal digits of pi via BBP.")
    parser.add_argument("--digits", type=int, default=8, help="Number of hex digits (default: 8).")
    args = parser.parse_args()

    extracted = "".join(pi_hex_digit(d) for d in range(args.digits))
    print(f"BBP extracted hex digits of pi: 3.{extracted}")
    print(f"Known reference hex digits of pi: 3.243F6A8885A308D3")
    print(f"Float sanity check (pi):          {math.pi:.15f}")


if __name__ == "__main__":
    main()

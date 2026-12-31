"""Chapter 27: Recurrence Relations and Generating Functions.

Compare Fibonacci numbers F_n computed by exact integer recurrence against
Binet's closed-form formula and verify the Catalan recurrence
  C_n = sum_{k=0}^{n-1} C_k * C_{n-1-k} = binomial(2n, n) / (n + 1).

Usage:
    python3 codes/chapter_27.py --n 15
"""
from __future__ import annotations

import argparse
import math


def catalan_rec(n: int) -> list[int]:
    c = [1]
    for k in range(1, n + 1):
        c.append(sum(c[i] * c[k - 1 - i] for i in range(k)))
    return c


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify Fibonacci and Catalan recurrences.")
    parser.add_argument("--n", type=int, default=15)
    args = parser.parse_args()

    c_rec = catalan_rec(args.n)
    c_closed = [math.comb(2 * k, k) // (k + 1) for k in range(args.n + 1)]
    print(f"Catalan numbers C_0..C_{args.n}: {c_rec}")
    print(f"Matches binomial(2n,n)/(n+1): {c_rec == c_closed}")

    phi = (1.0 + math.sqrt(5.0)) / 2.0
    a, b = 0, 1
    for _ in range(args.n):
        a, b = b, a + b
    binet = (phi ** args.n) / math.sqrt(5.0)
    print(f"Fibonacci F_{args.n}: exact={a}, Binet round={round(binet)}, diff={abs(a - binet):.3e}")


if __name__ == "__main__":
    main()

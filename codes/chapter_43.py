"""Chapter 43: Period Doubling and Feigenbaum Constants.

Verify Feigenbaum's delta constant using the classic superstable period-doubling
parameter values R_1, R_2, R_3, R_4, R_5 of the logistic map x -> r*x*(1-x).

Usage:
    python3 codes/chapter_43.py
"""
from __future__ import annotations


def main() -> None:
    # Known superstable parameter values for 2^k-cycles of x -> r*x*(1-x)
    rs = [2.0, 3.2360679775, 3.4985616993, 3.5546408628, 3.5666673799]
    feigenbaum = 4.6692016091
    print(f"Reference Feigenbaum delta = {feigenbaum}")
    for i in range(2, len(rs)):
        ratio = (rs[i - 1] - rs[i - 2]) / (rs[i] - rs[i - 1])
        print(f"  (R_{i-1}-R_{i-2})/(R_{i}-R_{i-1}) = {ratio:.6f}  (err={abs(ratio-feigenbaum):.4f})")


if __name__ == "__main__":
    main()

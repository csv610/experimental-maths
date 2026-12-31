"""Chapter 55: Artificial Intelligence and Automated Mathematical Discovery.

Demonstrate automated conjecture generation via symbolic regression over
small polynomial templates: given finite data points (n, f(n)), discover
the lowest-degree polynomial matching the data using Newton forward differences.

Usage:
    python3 codes/chapter_55.py
"""
from __future__ import annotations


def finite_differences(seq: list[int]) -> list[list[int]]:
    table = [seq[:]]
    while len(table[-1]) > 1 and any(x != 0 for x in table[-1]):
        prev = table[-1]
        table.append([prev[i + 1] - prev[i] for i in range(len(prev) - 1)])
    return table


def main() -> None:
    # Mystery sequence: sum of first n squares = n(n+1)(2n+1)/6
    seq = [sum(k * k for k in range(1, n + 1)) for n in range(1, 8)]
    diffs = finite_differences(seq)
    print("Input sequence (n=1..7):", seq)
    for order, row in enumerate(diffs):
        print(f"  Delta^{order}: {row}")
    # First row whose entries are all equal gives polynomial degree
    deg = next(i for i, r in enumerate(diffs) if len(set(r)) == 1)
    print(f"Detected polynomial degree: {deg}")


if __name__ == "__main__":
    main()

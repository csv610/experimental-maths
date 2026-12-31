"""Chapter 52: Exhaustive Searches and Computer-Assisted Proofs.

Solve the 8-queens problem by exhaustive backtracking and count all 92
solutions (12 fundamental up to dihedral symmetry D_4).

Usage:
    python3 codes/chapter_52.py --n 8
"""
from __future__ import annotations

import argparse


def solve_n_queens(n: int) -> int:
    cols: set[int] = set()
    diag1: set[int] = set()
    diag2: set[int] = set()
    count = 0

    def place(row: int) -> None:
        nonlocal count
        if row == n:
            count += 1
            return
        for c in range(n):
            if c in cols or (row - c) in diag1 or (row + c) in diag2:
                continue
            cols.add(c)
            diag1.add(row - c)
            diag2.add(row + c)
            place(row + 1)
            cols.remove(c)
            diag1.remove(row - c)
            diag2.remove(row + c)

    place(0)
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Exhaustive N-queens counter.")
    parser.add_argument("--n", type=int, default=8)
    args = parser.parse_args()

    print(f"N-queens exhaustive solution count for N={args.n}: {solve_n_queens(args.n)}")


if __name__ == "__main__":
    main()

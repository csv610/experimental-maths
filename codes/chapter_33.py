"""Chapter 33: Mobius Transformations and Complex Geometry.

Apply a Mobius transformation f(z) = (a*z + b) / (c*z + d) in C, verify
the invariance of the cross-ratio (z1, z2; z3, z4), and compute fixed points.

Usage:
    python3 codes/chapter_33.py
"""
from __future__ import annotations

import cmath


def mobius(z: complex, a: complex, b: complex, c: complex, d: complex) -> complex:
    return (a * z + b) / (c * z + d)


def cross_ratio(z1: complex, z2: complex, z3: complex, z4: complex) -> complex:
    return ((z1 - z3) * (z2 - z4)) / ((z1 - z4) * (z2 - z3))


def main() -> None:
    a, b, c, d = 2 + 1j, 1 - 1j, 1j, 3 + 0j
    pts = [1 + 0j, 0 + 1j, -1 + 2j, 2 - 1j]
    img = [mobius(z, a, b, c, d) for z in pts]
    cr1 = cross_ratio(*pts)
    cr2 = cross_ratio(*img)
    print(f"Determinant ad - bc = {a * d - b * c}")
    print(f"Cross-ratio before: {cr1:.8f}")
    print(f"Cross-ratio after:  {cr2:.8f}")
    print(f"Invariance error:   {abs(cr1 - cr2):.3e}")


if __name__ == "__main__":
    main()

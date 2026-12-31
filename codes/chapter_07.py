"""Chapter 07: Symbolic Computation with SymPy.

Demonstrate symbolic polynomial manipulation (addition, multiplication,
exact differentiation, and evaluation). Uses SymPy if installed; otherwise
falls back to a pure-Python sparse polynomial dictionary representation.

Usage:
    python3 codes/chapter_07.py
"""
from __future__ import annotations

try:
    import sympy as sp
    HAS_SYMPY = True
except ImportError:
    HAS_SYMPY = False


def poly_diff(coeffs: list[int]) -> list[int]:
    """Differentiate a polynomial sum(coeffs[k] * x^k) exactly."""
    return [k * coeffs[k] for k in range(1, len(coeffs))]


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    """Multiply two polynomials over Z exactly."""
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    return res


def format_poly(coeffs: list[int]) -> str:
    terms = []
    for k in range(len(coeffs) - 1, -1, -1):
        c = coeffs[k]
        if c == 0:
            continue
        if k == 0:
            terms.append(f"{c}")
        elif k == 1:
            terms.append(f"{c}*x" if c != 1 else "x")
        else:
            terms.append(f"{c}*x^{k}" if c != 1 else f"x^{k}")
    return " + ".join(terms) if terms else "0"


def main() -> None:
    if HAS_SYMPY:
        x = sp.Symbol("x")
        p = (x - 1) * (x - 2) * (x - 3)
        print("Using SymPy", sp.__version__)
        print("Factored:  ", p)
        print("Expanded:  ", sp.expand(p))
        print("Derivative:", sp.diff(p, x))
        print("Roots:     ", sp.solve(p, x))
    else:
        print("SymPy not installed; using built-in exact polynomial engine.")
        # (x - 1)(x - 2)(x - 3)
        p = poly_mul(poly_mul([-1, 1], [-2, 1]), [-3, 1])
        dp = poly_diff(p)
        print("Expanded:  ", format_poly(p))
        print("Derivative:", format_poly(dp))
        print("Check roots:", [sum(c * (r ** k) for k, c in enumerate(p)) for r in (1, 2, 3)])


if __name__ == "__main__":
    main()

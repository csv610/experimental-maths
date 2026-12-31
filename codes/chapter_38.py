"""Chapter 38: Mandelbrot and Julia Sets.

Compute an ASCII rendering of the Mandelbrot set M = {c in C : z_{n+1}=z_n^2+c
stays bounded from z_0=0} and test specific points (0, -1, -2, 0.25, 0.26).

Usage:
    python3 codes/chapter_38.py
"""
from __future__ import annotations


def escape_iter(c: complex, max_iter: int = 80) -> int:
    z = 0j
    for k in range(max_iter):
        if z.real * z.real + z.imag * z.imag > 4.0:
            return k
        z = z * z + c
    return max_iter


def main() -> None:
    print("Escape-time test for key points on the real axis:")
    for c in (-2.0, -1.0, 0.0, 0.25, 0.26, 1.0):
        print(f"  c = {c:5.2f} -> escape_iter = {escape_iter(c)}")

    chars = " .:-=+*#%@"
    max_iter = 40
    print("\nMandelbrot set (Re in [-2.1, 0.8], Im in [-1.2, 1.2]):")
    for row in range(21):
        im = 1.2 - row * 2.4 / 20.0
        line = []
        for col in range(61):
            re = -2.1 + col * 2.9 / 60.0
            it = escape_iter(complex(re, im), max_iter)
            line.append("#" if it == max_iter else chars[min(len(chars) - 2, it // 4)])
        print("".join(line))


if __name__ == "__main__":
    main()

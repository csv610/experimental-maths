"""Chapter 20: Fourier Series, Transforms and Numerical Discovery.

Compute a pure-Python Discrete Fourier Transform (DFT) on a composite
sinusoidal signal and demonstrate spectral peak recovery plus the Gibbs
overshoot of a partial Fourier series for a square wave.

Usage:
    python3 codes/chapter_20.py
"""
from __future__ import annotations

import cmath
import math


def dft(x: list[float]) -> list[complex]:
    n = len(x)
    out = []
    for k in range(n):
        s = sum(x[j] * cmath.exp(-2j * math.pi * k * j / n) for j in range(n))
        out.append(s)
    return out


def square_fourier(x: float, harmonics: int) -> float:
    return (4.0 / math.pi) * sum(math.sin((2 * m + 1) * x) / (2 * m + 1) for m in range(harmonics))


def main() -> None:
    n = 64
    signal = [math.sin(2 * math.pi * 3 * j / n) + 0.5 * math.cos(2 * math.pi * 7 * j / n) for j in range(n)]
    spec = dft(signal)
    peaks = [(k, abs(spec[k]) / (n / 2)) for k in range(n // 2) if abs(spec[k]) > 1.0]
    print("1. Recovered spectral peaks (frequency, amplitude):", [(k, round(a, 6)) for k, a in peaks])

    print("\n2. Gibbs phenomenon overshoot near x = 0+ for square wave:")
    for H in (5, 20, 80):
        xs = [math.pi / (2 * H) * (i / 20.0) for i in range(1, 60)]
        peak = max(square_fourier(x, H) for x in xs)
        print(f"   H={H:2d} harmonics: max={peak:.6f}  (Gibbs limit ~ 1.178980)")


if __name__ == "__main__":
    main()

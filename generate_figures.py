"""Generate standalone publication-quality SVG figures using only Python stdlib.

Outputs into figures/:
  - logistic_bifurcation.svg  (Chapters 42-43)
  - convergence_rates.svg     (Chapters 16-17)
  - random_walk_scaling.svg   (Chapter 47)

Usage:
    python3 generate_figures.py
"""
from __future__ import annotations

import math
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent / "figures"


def make_logistic_bifurcation() -> None:
    w, h = 800, 460
    pad = 50
    points = []
    steps_r = 320
    for i in range(steps_r + 1):
        r = 2.5 + (1.5 * i / steps_r)
        x = 0.2
        for _ in range(200):
            x = r * x * (1.0 - x)
        for _ in range(60):
            x = r * x * (1.0 - x)
            px = pad + (r - 2.5) / 1.5 * (w - 2 * pad)
            py = (h - pad) - x * (h - 2 * pad)
            points.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="0.6" fill="#1d4ed8" fill-opacity="0.35"/>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<line x1="{pad}" y1="{h-pad}" x2="{w-pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<text x="{w/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold">Logistic Map Bifurcation Diagram (r in [2.5, 4.0])</text>'
        f'<text x="{w/2}" y="{h-15}" text-anchor="middle" font-family="sans-serif" font-size="13">Parameter r</text>'
        f'<text x="18" y="{h/2}" text-anchor="middle" font-family="sans-serif" font-size="13" transform="rotate(-90 18 {h/2})">Attractor x</text>'
        + "".join(points)
        + "</svg>"
    )
    (OUT / "logistic_bifurcation.svg").write_text(svg, encoding="utf-8")


def make_convergence_rates() -> None:
    w, h = 720, 420
    pad = 55
    # Error curves for N = 2..16 terms of Leibniz vs 1x Aitken
    partial = []
    s = 0.0
    for k in range(18):
        s += ((-1.0) ** k) / (2 * k + 1)
        partial.append(4.0 * s)
    ait = [
        partial[i] - (partial[i + 1] - partial[i]) ** 2 / (partial[i + 2] - 2 * partial[i + 1] + partial[i])
        for i in range(len(partial) - 2)
    ]

    def to_xy(idx: int, err: float) -> tuple[float, float]:
        x = pad + idx / 15.0 * (w - 2 * pad)
        log_e = max(-8.0, min(0.0, math.log10(max(err, 1e-12))))
        y = pad + (-log_e) / 8.0 * (h - 2 * pad)
        return x, y

    raw_pts = " ".join(f"{x:.1f},{y:.1f}" for i in range(16) for x, y in [to_xy(i, abs(partial[i] - math.pi))])
    ait_pts = " ".join(f"{x:.1f},{y:.1f}" for i in range(16) for x, y in [to_xy(i, abs(ait[i] - math.pi))])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<line x1="{pad}" y1="{h-pad}" x2="{w-pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<polyline fill="none" stroke="#dc2626" stroke-width="2.5" points="{raw_pts}"/>'
        f'<polyline fill="none" stroke="#2563eb" stroke-width="2.5" points="{ait_pts}"/>'
        f'<text x="{w/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold">Leibniz Series vs. Aitken Acceleration (log10 Error)</text>'
        f'<text x="{w-pad-10}" y="{pad+20}" text-anchor="end" font-family="sans-serif" font-size="12" fill="#dc2626">Raw Leibniz</text>'
        f'<text x="{w-pad-10}" y="{pad+38}" text-anchor="end" font-family="sans-serif" font-size="12" fill="#2563eb">Aitken Δ²</text>'
        f'<text x="{w/2}" y="{h-15}" text-anchor="middle" font-family="sans-serif" font-size="13">Iteration index n</text>'
        f'<text x="18" y="{h/2}" text-anchor="middle" font-family="sans-serif" font-size="13" transform="rotate(-90 18 {h/2})">log10(|error|)</text>'
        + "</svg>"
    )
    (OUT / "convergence_rates.svg").write_text(svg, encoding="utf-8")


def make_random_walk_scaling() -> None:
    w, h = 720, 420
    pad = 55
    rng = random.Random(2026)
    ns = [25, 100, 225, 400, 625, 900]
    theory = []
    emp = []
    for n in ns:
        vals = [sum(1 if rng.getrandbits(1) else -1 for _ in range(n)) for _ in range(400)]
        rms = math.sqrt(sum(v * v for v in vals) / len(vals))
        emp.append((n, rms))
        theory.append((n, math.sqrt(n)))

    def to_xy(n: float, yval: float) -> tuple[float, float]:
        x = pad + (n / 900.0) * (w - 2 * pad)
        y = (h - pad) - (yval / 32.0) * (h - 2 * pad)
        return x, y

    th_pts = " ".join(f"{x:.1f},{y:.1f}" for n, v in theory for x, y in [to_xy(n, v)])
    dots = "".join(
        f'<circle cx="{to_xy(n, v)[0]:.1f}" cy="{to_xy(n, v)[1]:.1f}" r="4.5" fill="#16a34a"/>'
        for n, v in emp
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<line x1="{pad}" y1="{h-pad}" x2="{w-pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{h-pad}" stroke="#111" stroke-width="1.5"/>'
        f'<polyline fill="none" stroke="#111827" stroke-dasharray="6,4" stroke-width="2" points="{th_pts}"/>'
        + dots
        + f'<text x="{w/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold">1D Random Walk Diffusive Scaling: RMS vs. √N</text>'
        f'<text x="{w/2}" y="{h-15}" text-anchor="middle" font-family="sans-serif" font-size="13">Walk length N</text>'
        f'<text x="18" y="{h/2}" text-anchor="middle" font-family="sans-serif" font-size="13" transform="rotate(-90 18 {h/2})">RMS displacement</text>'
        + "</svg>"
    )
    (OUT / "random_walk_scaling.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    make_logistic_bifurcation()
    make_convergence_rates()
    make_random_walk_scaling()
    print(f"Generated 3 SVG figures in {OUT}/")


if __name__ == "__main__":
    main()

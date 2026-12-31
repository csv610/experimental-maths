"""Chapter 05: Designing Reproducible Mathematical Experiments.

Demonstrate a reproducible experimental harness with explicit parameters,
fixed random seed, environment metadata, and deterministic JSON output.
The example estimates pi via Monte Carlo sampling inside the unit square
and records the exact error against math.pi across increasing sample sizes.

Usage:
    python3 codes/chapter_05.py --seed 2026 --trials 10000
"""
from __future__ import annotations

import argparse
import json
import math
import platform
import random
import sys


def estimate_pi(trials: int, seed: int) -> dict[str, object]:
    """Estimate pi by deterministic seeded Monte Carlo sampling."""
    if trials <= 0:
        raise ValueError("trials must be positive")
    rng = random.Random(seed)
    inside = 0
    for _ in range(trials):
        x = rng.random()
        y = rng.random()
        if x * x + y * y <= 1.0:
            inside += 1
    estimate = 4.0 * inside / trials
    error = abs(estimate - math.pi)
    # Standard error of 4 * p_hat where p = pi / 4
    se = 4.0 * math.sqrt((math.pi / 4.0) * (1.0 - math.pi / 4.0) / trials)
    return {
        "seed": seed,
        "trials": trials,
        "inside": inside,
        "estimate": estimate,
        "abs_error": error,
        "expected_se": se,
        "within_3_se": error <= 3.0 * se,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a reproducible, seeded Monte Carlo estimate of pi."
    )
    parser.add_argument("--seed", type=int, default=2026, help="PRNG seed (default: 2026).")
    parser.add_argument("--trials", type=int, default=10000, help="Number of samples (default: 10000).")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON metadata.")
    args = parser.parse_args()

    result = estimate_pi(args.trials, args.seed)
    record = {
        "experiment": "chapter_05_monte_carlo_pi",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "result": result,
    }

    if args.json:
        print(json.dumps(record, indent=2))
    else:
        print(f"Python {record['python']} | Seed={args.seed} | Trials={args.trials}")
        print(f"Estimate:    {result['estimate']:.8f}")
        print(f"True pi:     {math.pi:.8f}")
        print(f"Abs error:   {result['abs_error']:.8e} (expected SE: {result['expected_se']:.8e})")
        print(f"Within 3 SE: {result['within_3_se']}")


if __name__ == "__main__":
    main()

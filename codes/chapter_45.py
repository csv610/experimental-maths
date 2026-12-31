"""Chapter 45: Experimental Investigation of Nonlinear Systems.

Integrate the undamped nonlinear pendulum theta'' + sin(theta) = 0 using
classical 4th-order Runge-Kutta (RK4) and track mechanical energy drift
over time to verify numerical accuracy.

Usage:
    python3 codes/chapter_45.py
"""
from __future__ import annotations

import math


def rk4_step(theta: float, omega: float, dt: float) -> tuple[float, float]:
    def f(t: float, w: float) -> tuple[float, float]:
        return w, -math.sin(t)

    k1t, k1w = f(theta, omega)
    k2t, k2w = f(theta + 0.5 * dt * k1t, omega + 0.5 * dt * k1w)
    k3t, k3w = f(theta + 0.5 * dt * k2t, omega + 0.5 * dt * k2w)
    k4t, k4w = f(theta + dt * k3t, omega + dt * k3w)
    return (
        theta + (dt / 6.0) * (k1t + 2 * k2t + 2 * k3t + k4t),
        omega + (dt / 6.0) * (k1w + 2 * k2w + 2 * k3w + k4w),
    )


def energy(theta: float, omega: float) -> float:
    return 0.5 * omega * omega + (1.0 - math.cos(theta))


def main() -> None:
    theta, omega = 1.0, 0.0
    e0 = energy(theta, omega)
    print(f"Initial energy E(0) = {e0:.12f}")
    dt = 0.05
    for step in range(1, 201):
        theta, omega = rk4_step(theta, omega, dt)
        if step in (50, 100, 150, 200):
            e = energy(theta, omega)
            print(f"  t={step*dt:5.2f}: theta={theta:+.6f}, energy_drift={e - e0:+.3e}")


if __name__ == "__main__":
    main()

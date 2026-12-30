"""Observe convergence of a midpoint quadrature rule for exp(-x^2)."""
from math import exp, sqrt, pi

def midpoint(n):
    h=1/n
    return h*sum(exp(-((k+0.5)*h)**2) for k in range(n))

def main():
    target=sqrt(pi)/2
    for n in (20, 40, 80, 160):
        value=midpoint(n)
        print(f"n={n:4d} value={value:.12f} abs_error={abs(value-target):.3e}")

if __name__ == "__main__": main()

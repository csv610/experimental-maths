"""Compare exact integer arithmetic with a floating-point computation."""
from math import fsum

def main(n=10000):
    exact = sum(1 for k in range(1, n + 1))
    forward = sum(1.0 / n for _ in range(n))
    backward = fsum(1.0 / n for _ in range(n))
    print(f"count={exact}; ordinary sum={forward:.17g}; fsum={backward:.17g}")
    print("absolute errors:", abs(forward-1), abs(backward-1))

if __name__ == "__main__": main()

"""Compare rational approximations to a constant using exact fractions."""
from fractions import Fraction
from math import pi

def main(max_denominator=1000):
    q = Fraction(pi).limit_denominator(max_denominator)
    print("candidate:", q, "denominator:", q.denominator)
    print("approximation:", float(q), "error:", abs(float(q)-pi))

if __name__ == "__main__": main()

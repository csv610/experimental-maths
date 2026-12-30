"""Finite evidence is not a proof: test a proposed claim on a declared domain."""
from math import isqrt

def is_prime(n):
    if n < 2: return False
    return all(n % d for d in range(2, isqrt(n) + 1))

def main(limit=100):
    data = [(n, is_prime(n)) for n in range(limit + 1)]
    print("tested integers:", len(data), "primes found:", sum(p for _, p in data))
    print("first primes:", [n for n, p in data if p][:10])

if __name__ == "__main__": main()

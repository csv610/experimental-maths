"""Sieve primes and summarize gaps in a finite interval."""
from math import isqrt

def primes_to(n):
    sieve=bytearray(b"\x01")*(n+1)
    if n>=0: sieve[0]=0
    if n>=1: sieve[1]=0
    for p in range(2,isqrt(n)+1):
        if sieve[p]: sieve[p*p:n+1:p]=b"\x00"*((n-p*p)//p+1)
    return [k for k in range(2,n+1) if sieve[k]]

def main(limit=1000):
    ps=primes_to(limit); gaps=[b-a for a,b in zip(ps,ps[1:])]
    print("count:",len(ps),"max gap:",max(gaps,default=0),"first gaps:",gaps[:20])

if __name__ == "__main__": main()

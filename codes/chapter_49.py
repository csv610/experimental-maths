"""Fixed-seed Monte Carlo estimate with a plug-in sampling error."""
import random
from math import pi,sqrt
def main(n=100000,seed=2026):
 rng=random.Random(seed); hits=sum(rng.random()**2+rng.random()**2<=1 for _ in range(n)); p=hits/n; est=4*p
 print(f"seed={seed} trials={n} estimate={est:.7f} actual_error={abs(est-pi):.3g} plug_in_SE={4*sqrt(p*(1-p)/n):.3g}")
if __name__=="__main__": main()

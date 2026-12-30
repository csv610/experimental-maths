"""Explore orbit tails of the logistic map across parameter values."""
def main():
 for r in (2.8,3.2,3.5,3.56,3.9):
  x=.2
  for _ in range(2000): x=r*x*(1-x)
  tail=[]
  for _ in range(24): x=r*x*(1-x); tail.append(round(x,6))
  print(f"r={r}: distinct rounded tail values={len(set(tail))}; tail={tail[:8]}")
if __name__=="__main__": main()

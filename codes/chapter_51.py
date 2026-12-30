"""Exhaustively check a finite Boolean constraint and report all models."""
from itertools import product
def main():
 models=[(a,b,c) for a,b,c in product((False,True),repeat=3) if (a or b) and (not a or c) and (not b or c)]
 print("number of assignments checked:",8,"models:",models)
 print("the encoding and the mathematical claim still require justification")
if __name__=="__main__": main()

"""Compute e with Decimal arithmetic and record precision explicitly."""
from decimal import Decimal,localcontext
def main(prec=100):
 with localcontext() as ctx:
  ctx.prec=prec+10; total=Decimal(1); term=Decimal(1); k=0
  while term>Decimal(10)**(-(prec+5)):
   k+=1; term/=k; total+=term
  print("requested digits:",prec,"terms:",k,"e:",+total)
if __name__=="__main__": main()

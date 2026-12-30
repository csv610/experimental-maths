"""Count retained cells in finite Sierpinski-carpet approximations."""
def main(depth=5):
 side=3**depth; retained=0
 for y in range(side):
  for x in range(side):
   a,b=x,y; keep=True
   while a or b:
    if a%3==1 and b%3==1: keep=False; break
    a//=3; b//=3
   retained+=keep
 print(f"depth={depth} side={side} retained={retained} expected={8**depth}")
if __name__=="__main__": main()

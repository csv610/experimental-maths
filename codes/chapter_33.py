"""Exact orientation experiments on integer-coordinate points."""
def orient(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def main():
 pts=[(0,0),(2,1),(1,3)]; d=orient(*pts); print("orientation determinant:",d,"signed area:",d/2)
 print("collinear test:",orient((0,0),(1,1),(2,2))==0)
if __name__=="__main__": main()

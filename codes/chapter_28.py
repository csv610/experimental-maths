"""Enumerate simple graphs on a small labeled vertex set and count edges."""
from itertools import combinations

def main(n=5):
    edges=list(combinations(range(n),2))
    # Each bit mask represents one labeled simple graph.
    degree_sums=[]
    for mask in range(1<<len(edges)):
        degree_sums.append(mask.bit_count())
    print(f"vertices={n}; graphs={len(degree_sums)}")
    print("edge-count frequencies:",[degree_sums.count(k) for k in range(len(edges)+1)])

if __name__ == "__main__": main()

"""Intersect the eight-cube spectral, graph-parity and three-section tests."""
from functools import cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys

# Import the exact spectrum generator in the adjacent affine certificate.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from affine.check import C, K, edges, spectra


def graph_histograms(program):
    raw = subprocess.check_output([str(Path(program).resolve()),"--unmarked"],text=True)
    graphs = [tuple(map(int,row.split())) for row in raw.splitlines()]
    assert len(set(graphs)) == len(graphs) == 3280
    assert all(len(g)==9 and all(0<=a<=b for a,b in zip(g,C)) for g in graphs)
    return graphs


@cache
def pair_values(k):
    # The four cells have sizes a,b,b,a. At most 4 min(a,b)
    # edges cross between the cells in the two distinguished directions.
    needed = edges(k)-k//2+1
    allowed = []
    for s in range(-k,k+1,4):
        a,b=(k+s)//4,(k-s)//4
        if max(a,b)<=64 and 2*(edges(a)+edges(b))+4*min(a,b)>=needed:
            allowed.append(s)
    return allowed


def residue_compatible(k, level, energy, odd):
    total = C[level]
    numbers = (total-odd, odd)
    residues = [(k*(1-level)+4*p)%8 for p in (0,1)]
    low = sum(num*min(r,8-r)**2 for num,r in zip(numbers,residues))
    if energy<low:
        return False
    if residues[0]%4==2:
        stride = 32
    else:
        any_zero = any(num and r==0 for num,r in zip(numbers,residues))
        stride = 64 if any_zero else 128
    if (energy-low)%stride:
        return False
    if level==2:
        high = 0
        for num,r in zip(numbers,residues):
            if num:
                avail = [a*a for a in pair_values(k) if a%8==r]
                if not avail:
                    return False
                high += num*max(avail)
        if energy>high:
            return False
    return True


# Integer linear functionals of (sum of pair squares, triple square,
# interior edge cap, crossing edge cap, induced edge parity).
PRICES = {
    18: [(4,5,0,64,-48)],
    20: [(2,1,0,32,16)],
    22: [(-480,77,53760,1920,-73920)],
    26: [(0,3,192,64,112),(0,0,3,1,-5)],
}


def triple_bounds(k):
    prices = PRICES.get(k,[])
    best = [None]*len(prices)
    if not prices:
        return []
    signs = list(product((1,-1),repeat=3))
    needed = edges(k)-k//2+1
    # Permutations of three coordinates permute the three unordered pairs freely.
    for u,v,w in combinations_with_replacement(pair_values(k),3):
        base = [k+a*b*u+a*c*v+b*c*w for a,b,c in signs]
        parity = ((3*k+u+v+w)//4)%2
        for z in range(0,k+1,4):  # global sign reversal on these axes negates z
            numer = [p+a*b*c*z for p,(a,b,c) in zip(base,signs)]
            if any(x<0 or x>256 or x%8 for x in numer):
                continue
            sizes=[x//8 for x in numer]
            inside=sum(edges(t) for t in sizes)
            crossing=sum(min(sizes[x],sizes[x^s]) for x in range(8)
                         for s in (1,2,4) if not x&s)
            if inside+crossing<needed:
                continue
            features=(u*u+v*v+w*w,z*z,inside,crossing,parity)
            for j,price in enumerate(prices):
                value=sum(a*b for a,b in zip(price,features))
                best[j]=value if best[j] is None else max(best[j],value)
    assert all(x is not None for x in best)
    return list(zip(prices,best))


def run(program):
    graphs=graph_histograms(program)
    groups=[{} for _ in range(9)]
    for i,g in enumerate(graphs):
        for j,count in enumerate(g):
            groups[j][count]=groups[j].get(count,0) | (1<<i)
    residual=[]
    for k in range(2,129,2):
        bounds=triple_bounds(k)
        @cache
        def graph_mask(j,energy):
            return sum(mask for odd,mask in groups[j].items()
                       if residue_compatible(k,j,energy,odd))
        possible_gaps=set()
        for u in spectra(k):
            mask=-1
            for level in range(2,9):
                mask &= graph_mask(level,u[level])
            if not mask:
                continue
            edge_moment=sum(a*b for a,b in zip(K[1],u))
            assert edge_moment%512==0
            e=edge_moment//512
            for odd,variants in groups[3].items():
                if mask & variants and all(
                    a*6*u[2]+b*u[3]+(35*c+21*d)*e+f*odd<=56*upper
                    for (a,b,c,d,f),upper in bounds):
                    possible_gaps.add(e-(edges(k)-k//2))
                    break
        graph_mask.cache_clear()
        if possible_gaps:
            residual.append(k)
            assert possible_gaps == {1}
    print("Balanced sizes with surviving integer spectra:", *residual)
    print(f"Excluded {64-len(residual)} of 64 positive even sizes; each survivor exceeds the conjectured internal-edge cap by exactly one edge.")
    assert residual==[38,40,42,44,46,82,84,86,88,90,102,104,106,108,110]


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Usage: python3 -B check.py /path/to/compiled-eight-residue-check")
    run(sys.argv[1])

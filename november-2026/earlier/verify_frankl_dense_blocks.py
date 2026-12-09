#!/usr/bin/env python3
"""Exact verification accompanying frankl_dense_blocks_and_transfer.pdf.

Run with Python 3.10+; no third-party packages are required.
These finite checks verify the stated examples and formulas. They do not
prove the unrestricted Frankl conjecture or infer universal claims from data.
The 524165-set example is checked through all 430 exact boundary profiles,
not by enumerating all its global sets.
"""
from itertools import combinations

# Dense-block checks
from fractions import Fraction
from collections import Counter
import json

def closure(gens):
 F={0}
 for g in gens:F|={a|g for a in list(F)}
 return F

def make_counter(r,b,h):
 W=(1<<r)-1
 M=b*h
 T=((1<<M)-1)<<r
 gens=[W^(1<<i) for i in range(r)]
 for j in range(M):
  R=T^(1<<(r+j));ell=j%b
  gens.append(R)
  gens.extend(R|(1<<v) for v in range(b) if v!=ell)
 F=closure(gens)
 counts=[sum(bool(A&(1<<v)) for A in F) for v in range(r+M)]
 S=1<<(b-1)
 expected_N=2*r+2*S+3+b*h*(S+r+1)
 expected_B=S+2*r+h*((b-1)*(S//2)+b*r)
 expected_I=r*(2+b*h)
 expected_T=expected_N-(S+2*r+3)
 assert len(F)==expected_N
 assert counts==[expected_B]*b+[expected_I]*(r-b)+[expected_T]*M
 assert all(2*c<len(F) for c in counts[:r])
 assert all(2*c>len(F) for c in counts[r:])
 # Direct independent union-closure check, beyond construction.
 assert all(A|B in F for A in F for B in F)
 return {'r':r,'b':b,'h':h,'generators':len(gens),'family_size':len(F),'boundary_counts':counts[:b],'interior_counts':counts[b:r],'external_counts':counts[r:],'local_deficit':len(F)-2*counts[0]}

def check_small_blocks():
 tested=0
 for b in range(0,5):
  for t in range(2,6):
   r=b+t;W=(1<<r)-1;I=W^((1<<b)-1)
   block={0,W}|{W^(1<<i) for i in range(r)}
   for mask in range(1,1<<(1<<b)):
    H={A for A in range(1<<b) if mask>>A&1}
    if not all(A|B in H for A in H for B in H):continue
    C={A|S for A in block for S in H}
    inter=(1<<b)-1
    for S in H:inter&=S
    q=b-inter.bit_count();m=len(H);u=t+q;N=m+u+1
    assert len(C)==N
    for y in range(b,r):
     count=sum(bool(A&(1<<y)) for A in C)
     assert count==u
     assert Fraction(count,N)>=Fraction(r,r+2**b+1)
    D=2*sum((A&((1<<b)-1)).bit_count() for A in C)-b*N
    if b and b*(r-1)>=2**(b-1):assert D>=0
    if b:
     Wdef=b*m-2*sum(A.bit_count() for A in H)
     assert Wdef<=2**(b-1)
    tested+=1
 return tested

def check_principal_chain(c):
 r=9;b=7;h=c+1;M=b*h
 W=(1<<r)-1;T=((1<<M)-1)<<r
 gens=[W^(1<<i) for i in range(r)]
 for j in range(M):
  R=T^(1<<(r+j));ell=j%b
  gens.append(R)
  gens.extend(R|(1<<v) for v in range(b) if v!=ell)
 full_traces=[T]
 R=T
 for k in range(c-1):
  R|=1<<(r+M+k)
  full_traces.append(R)
  gens.append(R)
 F=closure(gens)
 profile=Counter(A&~W for A in F)
 assert profile[0]==11
 assert all(profile[R]==138 for R in full_traces)
 assert len([R for R,N in profile.items() if N==138])==c
 assert all(N in (11,74,138) for N in profile.values())
 assert all((R&T)==T for R in full_traces)
 counts=[sum(bool(A&(1<<v)) for A in F) for v in range(r+M+c-1)]
 assert len(F)==11+74*M+138*c
 assert counts[:b]==[(len(F)-1)//2]*b
 assert all(2*x<len(F) for x in counts[:r])
 # Use a half trace of any smallest label and its omitted T-coordinate.
 witness=r
 assert counts[witness]==len(F)-85
 assert 2*counts[witness]>len(F)
 assert all(A|B in F for A in F for B in F)
 return {'full_chain_length':c,'half_traces_per_label':h,
         'family_size':len(F),'boundary_count':counts[0],
         'constructed_exterior_witness_count':counts[witness],
         'all_block_points_rare':True,'full_filter_principal':True}


# Two-minimal-full-trace example
from fractions import Fraction
import json

def verify_nonprincipal(d=5):
 p=q=6;b=11;r=13
 P0=(1<<p)-1
 PX=((1<<d)-1)<<p
 Q0=((1<<q)-1)<<(p+d)
 QX=((1<<d)-1)<<(p+d+q)
 P=P0|PX;Q=Q0|QX;a=1;bb=1<<(p+d)
 xs=[x<<p for x in range(1<<d)]
 ys=[y<<(p+d+q) for y in range(1<<d)]
 profile={0:('low',None)}
 def add(R,typ,label=None):
  val=(typ,label)
  assert R not in profile or profile[R]==val,(R,profile.get(R),val)
  profile[R]=val
 # Center label 0.
 for Y in ys:add((P0^a)|PX|(Q0^bb)|Y,'mid',0)
 # Rows, labels 1,...,5.
 for j in range(1,q):
  bit=1<<(p+d+j)
  for X in xs:add((P0^a)|X|(Q0^bit)|QX,'mid',j)
 # Columns, labels 6,...,10.
 for i in range(1,p):
  for Y in ys:add((P0^(1<<i))|PX|(Q0^bb)|Y,'mid',5+i)
 # Full traces.
 add(P,'full');add(Q,'full');add(P|Q,'full')
 for X in xs:add(Q|(P0^a)|X,'full')
 for Y in ys:add(P|(Q0^bb)|Y,'full')
 for i in range(1,p):add(Q|(P0^(1<<i))|PX,'full')
 for j in range(1,q):add(P|(Q0^(1<<(p+d+j)))|QX,'full')
 Bmask=(1<<b)-1
 def allowed(v):
  typ,l=v
  return 0 if typ=='low' else (Bmask^(1<<l) if typ=='mid' else Bmask)
 # Exact profile closure check: boundary cubes unite by union of their
 # available coordinate sets.
 for R,tr in profile.items():
  for S,ts in profile.items():
   assert R|S in profile
   assert (allowed(tr)|allowed(ts)) & ~allowed(profile[R|S]) == 0
 full=[R for R,v in profile.items() if v[0]=='full']
 mins=[R for R in full if not any(S!=R and S&R==S for S in full)]
 assert set(mins)=={P,Q} and P&Q==0
 S=1<<(b-1);A=r+2;Bw=S+r+1;Cw=2*S+r+1
 n=0;block=[0]*r;outside=[0]*(p+q+2*d)
 for R,(typ,label) in profile.items():
  if typ=='low':N=A;cb=[r]*b
  elif typ=='mid':N=Bw;cb=[r if i==label else S//2+r for i in range(b)]
  else:N=Cw;cb=[S+r]*b
  n+=N
  block=[x+y for x,y in zip(block,cb+[r]*(r-b))]
  for z in range(len(outside)):
   if R>>z&1:outside[z]+=N
 assert all(2*v<n for v in block)
 assert 2*outside[0]<n and 2*outside[p+d]<n
 assert min(outside[i] for i in range(len(outside)) if i not in (0,p+d))*2>n
 assert n==524165
 assert outside[0]==outside[p+d]==256808
 return {'d':d,'half_cube_traces':sum(t=='mid' for t,l in profile.values()),'full_cube_traces':len(full),'low_traces':1,'family_size':n,'boundary_counts':block[:b],'interior_counts':block[b:],'selected_outside_counts':[outside[0],outside[p+d]],'other_outside_counts':[v for i,v in enumerate(outside) if i not in(0,p+d)],'selected_pair_total':outside[0]+outside[p+d],'selected_pair_needed_for_half':n,'minimal_full_traces':2,'full_trace_common_intersection':0,'all_profile_unions_checked':True}


# Increasing-law obstruction
def pareto_example(k):
    P=(1<<k)-1
    Q=P<<k
    U={A for A in range(1<<(2*k)) if A&P==P or A&Q==Q}
    L={A for A in range(1<<(2*k))
       if (A&P).bit_count()==k-1 and (A&Q).bit_count()==k-1}
    F=U|L|{0}
    return U,L,F


def verify_pareto():
    k=5
    U,L,F=pareto_example(k)
    assert len(U)==63 and len(L)==25 and len(F)==89
    assert all(A|B in F for A in F for B in F)
    w={A:2 if A in U else 1 for A in F}
    assert all(w[A]<=w[B] for A in F for B in F if A|B==B)
    assert sum(w.values())==152
    for i in range(2*k):
        assert sum(bool(A>>i&1) for A in U)==47
        assert sum(bool(A>>i&1) for A in L)==20
        uniform=Fraction(sum(bool(A>>i&1) for A in F),len(F))
        tilted=Fraction(sum(w[A] for A in F if A>>i&1),sum(w.values()))
        assert uniform==Fraction(67,89)
        assert tilted==Fraction(3,4)
        assert uniform-tilted==Fraction(1,356)
    # Exact algebraic identities on representative integer k values;
    # the accompanying proof establishes the result for every k>=5.
    for k in range(5,31):
        u=2**(k+1)-1
        ell=k*k
        cu=3*2**(k-1)-1
        cl=k*(k-1)
        pU=Fraction(cu,u)
        pF=Fraction(cu+cl,u+ell+1)
        assert pU==Fraction(3,4)-Fraction(1,4*u)
        assert pF==Fraction(3,4)+Fraction(k*k-4*k-4,4*(u+ell+1))
        assert u*cl-(ell+1)*cu == 2**(k-1)*(k*k-4*k-3)+(k+1)>0
        t=k*k-4*k-3
        assert t>=2
        assert Fraction(t*cu+cl,t*u+ell+1)==Fraction(3,4)
        assert pU<pF and Fraction(2*k-2,2*k)>pU


    return {"family_size":89,"uniform_marginal":"67/89","tilted_marginal":"3/4","common_decrease":"1/356"}

# Rooted graphs and coordinate deletion
def maximal_independent_sets(rows, nr):
    """Rows are neighbor masks for the left part; return (left,right) masks."""
    nl = len(rows)
    ans = []
    for left in range(1 << nl):
        right = (1 << nr) - 1
        for i, neighbors in enumerate(rows):
            if left >> i & 1:
                right &= ~neighbors
        if any(not (left >> i & 1) and not (neighbors & right)
               for i, neighbors in enumerate(rows)):
            continue
        ans.append((left, right))
    return ans


def rooted_states(rows, nr):
    """Root is left vertex zero. C root occupancy is correctly zero."""
    nl = len(rows)
    classes = [[], [], []]
    for left in range(1 << nl):
        right = (1 << nr) - 1
        for i, neighbors in enumerate(rows):
            if left >> i & 1:
                right &= ~neighbors
        # Maximality at every left vertex except the root.
        if any(not (left >> i & 1) and not (rows[i] & right)
               for i in range(1, nl)):
            continue
        if left & 1:
            classes[0].append((left, right))
        elif rows[0] & right:
            classes[1].append((left, right))
        else:
            classes[2].append((left, right))
    a, b, c = map(len, classes)
    assert 0 <= c <= a <= b + c
    return classes


def glue(rows1, nr1, rows2, nr2):
    rows = [rows1[0] | (rows2[0] << nr1)]
    rows.extend(rows1[1:])
    rows.extend(r << nr1 for r in rows2[1:])
    return rows, nr1 + nr2


def verify_rooted_and_deletion():
    # A nonroot witness can cease to be light while the glued root remains heavy.
    h1, r1 = [1, 3, 7], 3
    h2, r2 = [14, 15, 14], 4
    s1, s2 = rooted_states(h1, r1), rooted_states(h2, r2)
    assert tuple(map(len, s1)) == (3, 1, 2)
    assert tuple(map(len, s2)) == (2, 1, 2)
    g, nr = glue(h1, r1, h2, r2)
    mis = maximal_independent_sets(g, nr)
    assert len(mis) == 11
    old_counts = [sum(bool(left >> i & 1) for left, _ in mis) for i in range(3)]
    assert old_counts == [6, 6, 3]
    assert Fraction(6, 11) < Fraction(3, 4)
    assert Fraction(6, 11) < Fraction(2, 3)
    assert Fraction(6, 11) > Fraction(2, 4)

    # The three ray tests for H1 have these exact coordinate-imbalance vectors.
    imb = [[len(states) - 2 * sum(bool(left >> i & 1) for left, _ in states)
            for i in range(3)] for states in s1]
    av, bv, cv = imb
    rays = [[av[i] + bv[i] for i in range(3)],
            [av[i] + bv[i] + cv[i] for i in range(3)],
            [bv[i] + cv[i] for i in range(3)]]
    assert rays == [[-2, 0, 2], [0, -2, 2], [3, -1, 1]]
    assert all(row[2] >= 0 for row in rays)  # Third left vertex is robustly light.

    # Check concrete interpretation of the second and third ray distributions.
    leaf_graph = h1.copy()
    leaf_graph[0] |= 1 << r1
    leaf_mis = maximal_independent_sets(leaf_graph, r1 + 1)
    assert len(leaf_mis) == sum(map(len, s1))
    leaf_imb = [len(leaf_mis) - 2 * sum(bool(left >> i & 1) for left, _ in leaf_mis)
                for i in range(3)]
    assert leaf_imb == rays[1]
    minus_root = maximal_independent_sets(h1[1:], r1)
    minus_imb = [len(minus_root)] + [
        len(minus_root) - 2 * sum(bool(left >> i & 1) for left, _ in minus_root)
        for i in range(2)]
    assert minus_imb == rays[2]

    # Union-closed deletion obstruction.
    generators = [(1, 5, 6), (2, 3, 4), (3, 5), (2, 6), (1,), (1, 4, 5, 6)]
    masks = [sum(1 << (i - 1) for i in g) for g in generators]
    family = {0}
    for gen in masks:
        family.update({u | gen for u in tuple(family)})
    assert len(family) == 22
    assert all(a | b in family for a, b in combinations(family, 2))
    counts = [sum(bool(u >> i & 1) for u in family) for i in range(6)]
    assert counts == [14, 14, 14, 11, 14, 14]
    original_max = Fraction(max(counts), len(family))
    assert original_max == Fraction(7, 11)
    rows = [sum(1 << j for j, gen in enumerate(masks) if gen >> i & 1)
            for i in range(6)]
    graph_mis = maximal_independent_sets(rows, 6)
    assert {63 ^ left for left, _ in graph_mis} == family
    expected = [(14, 10), (18, 12), (18, 12), (17, 11), (17, 11), (17, 11)]
    for deleted in range(6):
        projected = {u & ~(1 << deleted) for u in family}
        projected_counts = [sum(bool(u >> i & 1) for u in projected) for i in range(6)]
        assert (len(projected), max(projected_counts)) == expected[deleted]
        assert Fraction(max(projected_counts), len(projected)) > original_max
        reduced_rows = rows[:deleted] + rows[deleted + 1:]
        reduced_mis = maximal_independent_sets(reduced_rows, 6)
        assert len(reduced_mis) == len(projected)
        reduced_min = min(sum(bool(left >> i & 1) for left, _ in reduced_mis)
                          for i in range(5))
        assert len(reduced_mis) - reduced_min == max(projected_counts)
    return {"glued_MIS_count":11,"old_side_occupancies":[6,6,3],"deletion_family_size":22,"original_max":"7/11","projected_maxima":["5/7","2/3","2/3","11/17","11/17","11/17"]}

def main():
    report = {
        "sharp_threshold_obstruction": make_counter(9, 7, 2),
        "small_boundary_fiber_checks": check_small_blocks(),
        "principal_chain_cases": [check_principal_chain(c) for c in (1, 2, 3)],
        "two_minimal_full_traces": verify_nonprincipal(),
        "increasing_reweighting": verify_pareto(),
        "rooted_and_deletion": verify_rooted_and_deletion(),
        "minimum_r_by_boundary_size": [
            [b, max(b+2, 1+(2**(b-1)+b-1)//b)] for b in range(1, 13)
        ],
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

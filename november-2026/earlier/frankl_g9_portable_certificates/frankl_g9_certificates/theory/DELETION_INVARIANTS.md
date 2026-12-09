# Exact deletion pruning and a reciprocal-witness case split

These are necessary conditions for a minimum-support Frankl counterexample.
They do not prove that a counterexample has a reciprocal witness pair, and
they do not prove Frankl. No large search has been run in this directory.

## 1. Single-coordinate deletion

Let F be union-closed with m distinct members, coordinate counts f_x, and
strict deficits Delta_x=m-2f_x>0. For coordinate v put

    P_v = {S in F: v notin S and S union {v} in F},
    d_v = |P_v|,  d_vx = |{S in P_v: x in S}|.

Deleting v and deduplicating produces exactly m-d_v sets. Coordinate x!=v
then occurs f_x-d_vx times. If the projection satisfies Frankl, it has a
deletion witness v->x satisfying

    d_v - 2 d_vx >= Delta_x.                         (1)

Every coordinate of a minimum-support counterexample has such a witness.
The same is true at ground size 13 using a separately established theorem
for all families on at most 12 coordinates.

The family P_v is union-closed and is an upset inside
F_0(v)={S in F:v notin S}. If P_v is nonempty, it contains the largest member
Z_v=union F_0(v).

### A witness must occur in a paired lower set

In fact, every edge v->x between two originally rare coordinates satisfies

    d_vx >= 1,  hence d_v >= Delta_x+2.              (2)

Proof: if d_vx=0, then x is absent from Z_v and every x-occurrence contains v.
Every one of the d_v paired upper sets contains v and omits x. Consequently
f_v-f_x>=d_v, and

    Delta_x = Delta_v+2(f_v-f_x) > 2d_v,

contradicting (1), which requires d_v>=Delta_x. This proof only needs rarity
of v and x and a projection witness; it does not assume all other points
are rare.

Thus, with Delta_min=min_x Delta_x,

    d_v >= Delta_min+2 for every v                  (3)

in a minimum-support counterexample. In the odd-size member-minimal setting
with Delta_min=1, every coordinate direction has at least three induced
Boolean-cube edges. A witness edge is forbidden if x implies v on F.

### Borderline structure

If d_v=Delta_min+2, (1)--(2) force Delta_x=Delta_min and d_vx=1 for every
witness. The unique paired lower set containing x is Z_v. In particular,
when d_v=3, the witness is critical (Delta_x=1) and P_v is a chain of three
sets: removing Z_v leaves two sets missing x; their union cannot be Z_v,
so one contains the other.

## 2. Reciprocal three-collision witnesses

Suppose v and x are rare, v->x->v, and d_v=d_x=3. Then Delta_v=Delta_x=1
and d_vx=d_xv=1. There are proper subsets S,T of a set K, disjoint from
{v,x}, with

    S union T=K,
    P_v={S,K,K union {x}},
    P_x={T,K,K union {v}}.                           (4)

Proof of (4): let Q_v be the two members of P_v omitting x, and similarly
Q_x. For any A in Q_v and B in Q_x, union closure shows that
A union B union {x} is in P_v and contains x. It is therefore the unique
such member Z_v. Symmetrically A union B union {v}=Z_x. Hence all cross
unions A union B are the same set K=Z_v minus {x}=Z_x minus {v}. The same
unions show K belongs to both Q_v and Q_x. Their other members are S and T.

Write the two-coordinate fibers, after erasing v and x, as

    A: neither coordinate, B: v only, C: x only, D: both.

Then

    A intersection B={S,K}; A intersection C={T,K};
    B intersection C=B intersection D=C intersection D={K};
    |B|=|C|=b>=2, and |A|=|D|+1.

All members of A,B,C are subsets of K. Put E=A intersection D, e=|E|, and
let H=S intersection T be the shared core. Every R in E satisfies
R union S=R union T=K: those unions belong simultaneously to A,B,D or A,C,D,
respectively. Hence

    S symmetric-difference T is contained in every member of E.           (5)

The family E is union-closed and contains K.

## 3. A two-coordinate projection forces a four-point shared core

Deleting {v,x} and deduplicating gives m-e-4 sets. The duplicate occurrence
count at another coordinate y is

    e_y + 2*1[y in K] + 1[y in S] + 1[y in T],

where e_y counts E-members containing y. If d=|D|, then m=2(b+d)+1.

* If y is outside K, it occurs only in D and not in E. Its projected count
  is at most d-e, so its projected deficit is at least
  2b+e-3>=2. It cannot witness Frankl in the projection.
* If y is in S symmetric-difference T, (5) gives projected deficit
  Delta_y+e+2. If y was rare, it stays rare.
* If y is in H, its projected deficit is Delta_y-e+4+2e_y.

Therefore, if every original coordinate is rare and the two-coordinate
projection satisfies Frankl, some y in H must satisfy

    e-4-2e_y >= Delta_y >= 1.                       (6)

Since K belongs to E, e_y>=1, so e>=7. The sets in E vary only on H, giving
e_y>=e-2^(|H|-1). Combining with (6) yields

    7 <= e <= 2^|H|-5,  and consequently |H|>=4.    (7)

More generally, (6)--(7) hold whenever an originally rare coordinate becomes
abundant after this pair deletion, even if other original coordinates were
abundant. This makes the identities testable on actual small families.

## 4. Exact finite case partition at n=13

Fix v,x. The other coordinates partition into S minus T, T minus S, H, and
the exterior of K. Their sizes satisfy

    a>=1, b>=1, c>=4, d>=0, a+b+c+d=11.

There are exactly binomial(8,3)=56 ordered size cases. Interchanging v and x
interchanges a,b, so imposing a<=b leaves 34 cases. This is an exact split
for this reciprocal-three-pair subclass; there is no justification for
assuming all minimal counterexamples lie in it.

At each trace R subset K, the four fiber membership bits are restricted to:

    R=S: AB; R=T: AC; R=K: ABCD;
    all other R: empty, A only, B only, C only, D only, or AD.

At a trace not contained in K, only empty or D is possible. These local
states impose exactly the intersection data above. They can be supplemented
by exact family cardinality, strict coordinate counts, and union-closure
clauses, added lazily from an independent enumerator if desired.

This saves representation size compared with unrestricted powerset Horn
variables: there are 2^(n-2) traces, with six states only on 2^|K|-3 of them
and a Boolean D choice elsewhere. It also fixes the mandatory eight-set
configuration. It does not remove the need to enforce all union relations.

For a row-based M-set encoding, the simpler single-deletion conditions are
often cheaper: count distinct row pairs differing only in v, count which
lower rows contain x, and impose (1)--(2) for a chosen witness x. An incidence
graph alone does not make uniform MIS counting a polynomial-size constraint;
one must still enumerate canonical closed generator subsets or explicitly
encode the distinct union rows. The pruning proof does not depend on which
representation is chosen.

## 5. Exact gap relations on a shortest three-collision witness cycle

For any three-collision witness v->x, write P_v={L_v,M_v,Z_v} in increasing
order. The middle member M_v is the union of all family members omitting
both v and x. Indeed, for any such T, M_v union T is in P_v, contains M_v,
and omits x; it must therefore equal M_v.

Consider a shortest directed witness cycle v_1,...,v_r, r>=3, with every
cycle vertex having collision count three. Every cycle vertex is critical.
The set M_i=M_(v_i) contains all cycle vertices except v_i and v_(i+1):
otherwise that additional missing critical vertex would also be a witness,
and the resulting chord would give a shorter directed cycle. (A different
critical vertex occurs in Z_i: absence would give implication between two
equal-frequency coordinates, making them twins and contradicting d_i=3.)

Consequently M_(i-1) omits v_i and contains its successor v_(i+1). Unioning
it with either L_i or M_i produces the unique paired lower member containing
v_(i+1). Thus

    Z_i = M_i union M_(i-1) = L_i union M_(i-1),
    M_i minus L_i is contained in M_(i-1).

In particular L_i contains the predecessor cycle vertex v_(i-1). For a
three-cycle, L_i and M_i have the same trace on the cycle, so their nonempty
strict-chain gap lies outside the three cycle coordinates. These are exact
rank/gap/union constraints for an itinerary encoding. They neither bound the
cycle length nor prove that all collision counts can be assumed to be three.

## 6. Verified obstructions and sharpness examples

The witness digraph need not be acyclic. The family

    {a,b,ab,av,abv,bx,abx,abvx,abvxy}

is union-closed with nine sets; v,x each occur four times and form a
reciprocal three-collision witness pair. Adding the empty set and abvxyz
gives an 11-set example with v,x counts five. Other coordinates are abundant.

The verifier also constructs a 23-set example with a four-point core, e=7,
and an originally rare core coordinate that becomes abundant after deleting
the reciprocal pair. Thus the local bounds (7) can be attained; global
rarity supplies further constraints not resolved by this local calculation.

## Verification

Run `python round4/incidence_solver/verify_invariants.py` from the workspace
root. It uses only the standard library, checks 2321 exhaustive union-closed
families on at most four coordinates containing empty and full sets, checks
30 rare-to-rare deletion witness edges, and verifies the positive examples
above by independent direct projections and coordinate counts. Counterexample
testing checks union closure and all strict marginal inequalities directly,
without relying on any pruning invariant.

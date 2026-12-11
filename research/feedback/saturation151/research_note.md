# Saturation, directional edges and the 151-set case of Frankl's conjecture

Christopher D. Long research program — working deductions, 11 December 2026.

## Status

**The 151-set case is not eliminated.** This investigation proves new
structural consequences of the repository's existing minimum-counterexample
lemmas, extends an exact integer prefix computation to 151 members, and
tests stronger necessary-condition models. It does not supply a new
universal member-count lower bound.

The repository was inspected at commit
`a1f5ae552d37788ca96ba324942c7f660ef3bc1d` of
[long-mathematics/frankl-union-closed-sets](https://github.com/long-mathematics/frankl-union-closed-sets/tree/a1f5ae552d37788ca96ba324942c7f660ef3bc1d).
The existing theorem excludes all counterexamples through 150 members.
Every counterexample has at least three distinct incidence columns of
degree at least 75. Thus in a 151-member counterexample at least three
columns have degree exactly 75. These inputs and their full computational
certificate packages were not reproved in this investigation.

## New consequences

Choose a hypothetical 151-member counterexample with as few distinct
nonzero incidence columns as possible, and apply the repository's stable
normalization. Let n be that number of columns. A tight column has full
degree 75. A complete edge in direction i is a pair of members differing
only at i. Residual edges have both endpoints outside the empty member,
the top, and the n maximal omissions.

| Scope | New necessary condition |
| --- | --- |
| Every normalized minimum at 151 | 16 <= n <= 21; the new computation supplies n <= 21 |
| Exactly three tight columns | Each tight direction has at least seven complete edges and three residual edges |
| Exactly three tight columns, every other degree <= 73 | Each tight direction has at least nine complete edges and four residual edges |
| Exactly four tight columns | At least 5n+2 complete edges in total and at least 2n+1 residual edges |
| At least three tight columns | The saturation–intersection moment inequalities below |

The exactly-three total residual edge bounds are 2n+3 in general and
2n+6 when there is no degree-74 column. The old uniform bound was 2n.
The new local lemma and its complete proofs appear in the appendix.

There is also a useful dichotomy in the exactly-three branch. Each tight
direction either has at least nine complete edges, or shares an irreducible
basis member with a degree-74 column. Thus limited directional edge growth
forces additional near-saturation together with a generator incidence.

The ground-size upper bound is a statement about the minimum normalized
representative. It is not asserted for every unnormalized family with
151 members.

## Why aggregate excess feedback stalls

Write d_i for full degrees in this paragraph. The previously proved
degree-cap excess inequality is

\[
\sum_i(d_i-c)_+\ge m-B(c),
\]

where B(c) is a certified upper bound on family size under maximum degree
c. Through c=74 the existing 151-set theorem gives B(c)=2c as an upper
bound. At m=151, the three tight columns alone contribute

\[
3(75-c)\ge151-2c,\qquad 1\le c\le74,
\]

because the difference is 74-c. At higher caps the available bounds
are already at least 152, so they give no positive excess requirement
at m=151. Consequently repeatedly applying these scalar inequalities
does not strengthen the three-maxima condition at this size.

This explains why a structural return step is needed. The edge-base
lemma in the appendix provides such a step.

## Saturation forces additional pair intersections

Let R be the ordinary residual family, excluding the empty member, the
top and the n maximal omissions. Put

\[
L=|R|=149-n,\qquad k=75-n.
\]

In this section let r_i be the residual column degrees, and define

\[
I=\sum_i r_i=\sum_{A\in R}|A|,
\qquad
Q=\sum_i r_i^2
=\sum_{A,B\in R}|A\cap B|.
\]

The last sum uses ordered pairs, including diagonal pairs. In the
repository's rank variables it is
Q = sum_(a,b,u) (a+b-u) Y_(a,b,u), with both orientations for different
input ranks and Y_(a,a,a)=F_a.

Every full degree-75 column is maximal in the inclusion order of
supports: strict containment would force a larger degree. Each such
column occurs in exactly n of the removed nonempty marks. At least
three residual degrees therefore equal k.

For every integer a, every integer r satisfies
(r-a)(r-a-1) >= 0. Isolating any three degree-k columns gives

\[
\boxed{
Q-(2a+1)I+n a(a+1)
\ge3(k-a)(k-a-1).
}
\tag{1}
\]

These are linear inequalities in the existing pair-incidence variables.
They require no new histogram variables and remain valid when more
than three columns are tight.

Cauchy–Schwarz on the other n-3 columns gives the continuous form

\[
\boxed{
Q\ge3k^2+\frac{(I-3k)^2}{n-3}.
}
\tag{2}
\]

Its improvement over the ordinary Gram bound Q >= I^2/n is exactly

\[
\frac{3(nk-I)^2}{n(n-3)}.
\]

For the exact discrete envelope put M=n-3, T=I-3k,
a=floor(T/M), and b=T-Ma. Then

\[
Q\ge3k^2+(M-b)a^2+b(a+1)^2.
\]

This is the maximum of (1) over integer a. In an exactly-s-tight
branch, replace 3 by s. Every other residual degree lies between 2
and k-1, giving

\[
sk+2(n-s)\le I\le sk+(k-1)(n-s),
\]
\[
Q\le sk^2+(k+1)(I-sk)-2(k-1)(n-s).
\]

Stable leaves have the stronger residual cap k-4. These upper and lower
moment bounds can be combined with the known leaf count. If s=n, use
I=nk and Q=nk^2 instead of the quotient formulas.

## Exact extension of the prefix verification

The existing prefix program was extended to m=151 without changing its
mathematical inequalities or enumeration rules. Only parameter limits,
array axes and the already documented 128-bit multiplication fix were
changed. The extended source was compiled with undefined-behavior
sanitization enabled. Its exact integer calculations exclude every
normalized ground from 22 through 75, without sharding.

The parent computation independently replayed the completed range with
the following output:

```text
n=22 m=151 1/1 127/103 61241/13394 421492/15151 0/0
n=23 m=151 1/1 105/76 14871/1705 0/0 0/0
n=24 m=151 1/1 80/51 1471/24 0/0 0/0
n=25 m=151 1/1 55/30 3/0 0/0 0/0
PASS 22 75 151 151 5 0 1
```

The known marked-row bound excludes n>75. The earlier fifteen-point
theorem excludes 151 members on at most fifteen points. Together these
leave 16 <= n <= 21. A run at n=21 was stopped before a verdict and
contributes no exclusion.

The source hash is
`262726030b330623de24017cd18d38e5cd15e79ee1d996d0bf57726a75b7cbef`.
The bundle includes the complete source, observed output and array-bound
audit. The proof inputs are the repository's normalization and prefix
entropy reductions; this extension does not independently reprove them.

Combining the dimension range with the existing maximum-three-vertex
compressed-star theorem leaves 30, 33, 37, 40, 44 and 48 coarse star-size
partitions, respectively, or 232 altogether. These are column-order
types, not 232 actual set families.

## What the new numerical experiments establish

The numerical diagnostic reconstructs the repository's symmetric
rank, pair, Gram and entropy model, then adds saturation moment cuts,
the compressed-star restriction and, where relevant, the new edge
cuts. It uses Clarabel with Python, NumPy and SciPy. Its outputs are
relaxation diagnostics, not exact proof certificates.

Even the branch with exactly three tight columns, all other full
degrees at most 73, at least 2n+6 residual edges, and the new moment
bounds returned numerical feasible solutions for all six grounds.
These runs used empty-set input weight one; reported normalized primal
residuals were below 1.4e-10. The original experiment at n=16 with
weight two returned InsufficientProgress and is recorded as inconclusive.
No infeasibility claim is based on that termination.

The feasible objects have real rank and pair counts. They are not
counterexamples to Frankl and do not establish that any corresponding
integer family exists. They show that this relatively inexpensive
strengthening did not produce an exclusion.

## A surviving coarse three-column profile

For three distinguished tight points, the full eight trace populations,
in binary mask order, can be assigned

\[
(37,13,13,13,13,13,13,36).
\]

They sum to 151 and give each distinguished point degree 75. Each pair
has 52 disagreements. The ordinary residual profile at ground n is

\[
(36,13,13,12,13,12,12,38-n).
\]

It has L=149-n rows and each reserved residual degree is k=75-n.
A diagnostic tested this profile for every integer empty-set weight
from 0 through 64. It used exact OR convolution, the repository's
arbitrary-prefix deterministic-absence correction, a sorted-output
entropy bound on the closed zero-trace cell, and the minimum suffix
degree-deficit correction under the no-degree-74 assumption.

| n | Minimum upper-minus-lower entropy margin | Empty weight |
| ---: | ---: | ---: |
| 16 | 5767.404014 | 10 |
| 17 | 5246.037689 | 10 |
| 18 | 4693.363817 | 10 |
| 19 | 4141.058405 | 10 |
| 20 | 3588.763312 | 10 |
| 21 | 3034.484768 | 11 |

All margins are positive, so these coarse tests leave the profile alive.
The displayed profile is an integer marginal table, not a set family.
The entropy margins use floating-point logarithms and are diagnostic.
They should not be confused with the exact prefix exclusions above.

## The feedback gained and the remaining target

The new implications are

1. A lower bound on counterexample size forces saturated columns.
2. Minimality restricts their cooccurrence in irreducible generators.
3. The intersection-closure lemma forces extra complete and residual edges,
   or forces a degree-74 column with a specified generator incidence.
4. Those edge counts and saturation moments strengthen the incidence and
   entropy constraints.

The next model should retain the common three-column trace populations,
actual suffix degrees and rank-resolved generator union products in one
system. It should branch on exactly three, exactly four, and at least
five tight columns; the stronger small-saturation lemmas must not be
applied to the last branch. Triples at 151 must be handled afresh: the
triple-free reductions used to exclude 149 do not automatically transfer.

If 151 is eventually excluded, deleting a minimal member also excludes
152. This would give

\[
m_{\min}\ge153,\qquad B(75)\le150,\qquad d_3\ge76
\]

for every counterexample, providing the next step in the feedback.
Those conclusions remain conditional on the missing 151 exclusion.

## Source dependencies

- [151-set theorem and exact replay guide](https://github.com/long-mathematics/frankl-union-closed-sets/tree/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/entropy/finite/universal-frontier/universal151)
- [Normalization, directional minimizers and residual edges](https://github.com/long-mathematics/frankl-union-closed-sets/blob/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/entropy/finite/rank-entropy/rank.tex)
- [Existing three-tight-column basis and separation facts](https://github.com/long-mathematics/frankl-union-closed-sets/blob/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/research/full-conjecture/projection/README.md)
- [Degree-cap feedback, with 151 and 152 still unexcluded](https://github.com/long-mathematics/frankl-union-closed-sets/blob/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/research/feedback/README.md)
- [Existing cap-excess and closed-fiber intersection inequalities](https://github.com/long-mathematics/frankl-union-closed-sets/blob/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/research/feedback/feedback/fiber_feedback.md)
- [Existing prefix verifier](https://github.com/long-mathematics/frankl-union-closed-sets/tree/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/entropy/finite/universal-frontier/prefix)
- [Existing compressed-star bound](https://github.com/long-mathematics/frankl-union-closed-sets/blob/a1f5ae552d37788ca96ba324942c7f660ef3bc1d/research/feedback/orders/star_note.md)

The following appendix gives the new dimension-independent local proofs.


# Appendix: full directional-edge proofs

# Tight columns force additional directional edges

## Main consequence at 151 members

Let `F` be a counterexample minimizing its number of members and then its
number of distinct nonzero incidence columns. Work in the normalized,
stable form used in `entropy/finite/rank-entropy/rank.tex`. Write

\[
|F|=2t+1,\qquad \delta_y=t-d_y.
\]

A column is **tight** when its degree is `t`. If there are exactly three
tight columns, then **each tight direction has at least seven complete
edges and at least three edges wholly in the residual family**. Hence

\[
\sum_i r_i\ge 5n+6,\qquad
\#\{\text{residual edges}\}\ge 2n+3.
\]

At 151 members, `t=75`. This applies to the branch with exactly three
degree-75 columns. It does not exclude that branch, nor does it apply
without its exact-three hypothesis to an arbitrary three chosen tight
columns.

There is a useful stronger branch. If every other column has degree at
most `t-2` (at most 73 at 151 members), each tight direction has at least
**nine** complete edges and at least **four** residual edges. Thus

\[
\sum_i r_i\ge5n+12,\qquad
\#\{\text{residual edges}\}\ge2n+6.
\]

These are implications of the existing normalization and directional
lemmas, supplemented by the local intersection argument below. They are
not a new universal member-count theorem.

The same argument also gives a cut in the branch with **exactly four**
tight columns: at least `5n+2` full-family edges and `2n+1` residual
edges. See the cooccurrence graph argument below.

## The existing inputs

A basis member is a nonempty member that cannot be written as the union
of two proper members. Every nonempty member is a union of the basis
members it contains. Deleting any collection of basis members preserves
union closure.

In an odd minimum counterexample, any two basis members jointly miss a
tight column: otherwise their deletion leaves `2t-1` members with all
degrees at most `t-1`. When there are exactly three tight columns, it
follows that every basis member meets them in at most one point. Indeed,
a basis member meeting two, together with one containing the third,
would cover all three. A basis member containing all three is excluded
by deleting that single member.

Fix a direction `x`. Its edge-base family is

\[
P_x=\{B:x\notin B,\ B\in F,\ B\cup\{x\}\in F\}.
\]

Write `r=|P_x|` and

\[
j_y=|\{B\in P_x:y\in B\}|\quad(y\ne x),\qquad
d=\min_{y\ne x}(\delta_y+j_y).
\]

The established directional proof gives

\[
r\ge2d+1,
\]

and **every minimizer** of `delta_y+j_y` has `j_y>=2`. Consequently
`d>=2` and `r>=5`. In the stable normalized family, one may choose a
maximal-column minimizer whose direction-`x` edges include at least

\[
r-j_y-1\ge r-d-1
\]

edges wholly in the residual family. The latter is the family after
removing the empty set, the top, and the largest member avoiding each
coordinate. These statements are the external inputs from
`entropy/finite/rank-entropy/rank.tex`, under precisely its minimality
and normalization assumptions.

## A local lemma about intersections of edge bases

**Lemma.** Suppose `F` is separating, the incidence column of `y` is
maximal under inclusion (in particular, `y` may be a maximum-degree point), and
no basis member contains both `x` and `y`. Put `a=j_y>0`. Then

\[
\boxed{r\le a+2^{a-1}.}
\]

If the `a` edge bases containing `y` form an inclusion chain, the stronger
bound `r<=2a` holds.

**Proof.** Let `B_y` be the collection of all basis members containing
`y`. Its intersection is exactly `{y}`. For if another point `w` belonged
to every such basis member, it would belong to every row containing
`y`. Thus the support of `y` would be contained in that of `w`.
Maximality under inclusion forces equality of the supports, contrary to
separation.

The edge-base family `P_x` is union-closed. Moreover, for every `B` in
`P_x` and every row `A` of `F` omitting `x`, the union `B union A` is in
`P_x`: take its two lifts by unioning `A` with the two lifts of `B`.
Every member of `B_y` omits `x` by hypothesis.

Let `Q` be the subfamily of `P_x` containing `y`. For every `B` in
`P_x` omitting `y`, all rows `B union A`, with `A` in `B_y`, lie in `Q`.
Their intersection is

\[
\bigcap_{A\in B_y}(B\cup A)
=B\cup\bigcap_{A\in B_y}A
=B\cup\{y\}.
\]

Thus `B mapsto B union {y}` injects the `r-a` bases omitting `y` into
the closure of `Q` under nonempty intersections. Since `Q` is
union-closed, it has a top member. Intersecting with that top changes
nothing, so its intersection closure has at most `2^(a-1)` members:
intersections of subsets of the other `a-1` members, with the empty
intersection interpreted as the top. This proves the displayed bound.
If `Q` is a chain, its intersection closure has only `a` members. QED.

The first numerical consequences are

| `a=j_y` | Upper bound on `r` |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 7 |
| 4 | 12 |
| 5 | 21 |

The bounds here concern the actual edge-base family, not arbitrary
eight-cell tables on marked columns.

## Proof of the seven-edge consequence

Let the three tight columns be `x,y,z`, and fix the direction `x`.
Every basis member meets this triple at most once. The local lemma
applies to each of `y,z`, because they are maximum-degree points and
their basis members omit `x`.

The existing directional result says `r>=5`. The local lemma therefore
forces `j_y,j_z>=3`.

If `d=2`, every minimizing point has `j>=2`, so `delta+j=2` would require
`delta=0,j=2`. Such a point would be one of the other tight columns,
which has just been excluded. Therefore `d>=3`, and `r>=2d+1>=7`.
The residual-edge bound is

\[
r-d-1\ge d\ge3.
\]

Repeat for each of the three tight directions. The other directions
retain the existing bounds of five full-family and two residual edges.

More generally, a tight point with `r<=6` must share a basis member with
some other tight point: then `d=2`, a minimizing point is tight with
`j=2`, and the local lemma would otherwise force `r<=4`. This gives a
conditional incidence cut without fixing the number of tight columns.

## The cooccurrence graph and exactly four tight columns

On the tight columns, join `x,y` by an edge when a basis member contains
both. Denote this graph by `E`. A tight direction satisfies

\[
r_x\ge7-\min(2,\deg_E(x)).
\]

We have already proved that a vertex with no neighbor has `r_x>=7`.
If `r_x=5`, the projection has even size `2(t-2)` and maximum degree
`t-2`, and must have at least two maximum-degree points. (Delete a
member through a hypothetical unique maximum to obtain a smaller
counterexample.) Every such point is tight in the original family and
has `j=2`, by the directional minimizer lemma. The local intersection
lemma forces it to be a neighbor of `x` in `E`. Thus a vertex with only
one neighbor has `r_x>=6`.

Every tight vertex of `E` with degree at most one therefore supplies
at least three residual edges, instead of the baseline two. Consequently

\[
\sum_i r_i\ge5n+\sum_{x\text{ tight}}(2-\min(2,\deg_E(x))),
\]
\[
\#\{\text{residual edges}\}\ge
2n+|\{x\text{ tight}:\deg_E(x)\le1\}|.
\]

If there are exactly four tight columns, a basis member cannot contain
three of them: together with a basis member containing the fourth, it
would cover all four. Nor can `E` contain two disjoint edges, since
their two basis witnesses would cover all four. A simple graph with
matching number at most one is a star, a triangle with isolated
vertices, or a subgraph of one of these. On four vertices,

\[
\sum_x(2-\min(2,\deg_E(x)))\ge2,\qquad
|\{x:\deg_E(x)\le1\}|\ge1.
\]

The triangle with its isolated vertex attains both lower bounds. A
spanning star has three leaves and gives the stronger surplus three
for both counts. This proves the exact-four assertions above.

## No deficit-one column: nine edges

Return to the branch with exactly three tight columns `x,y,z`.
Assume all nontight degrees are at most `t-2`.

We first rule out `r=7`. The directional inequalities and the preceding
argument give `d=3`. The projected family has `2t-6=2(t-3)` members and
maximum degree `t-3`. It must have at least two columns at that degree.
If there were only one, delete a member minimal among those containing
it. The resulting smaller union-closed family has odd size
`2(t-3)-1` and all degrees at most `t-4`, contradicting minimum
cardinality. Nonempty union survives because more than one distinct
row remains.

Each projected maximum minimizes `delta+j`, and hence has `j>=2`.
The no-deficit-one hypothesis implies that a minimizer with value 3
must have `delta=0,j=3`. Thus both other tight columns `y,z` satisfy
`j_y=j_z=3`.

Now apply the local lemma with `a=3`. The seven-row family `P_x` has
three `y`-containing rows and four `y`-absent rows. All inequalities in
`r<=a+2^(a-1)=7` are equalities. The three `y`-containing rows cannot
form a chain. They must be two incomparable rows `A,C`, together with
their union `A union C`. Their intersection closure consists of

\[
A\cap C,\quad A,\quad C,\quad A\cup C.
\]

All four of these rows with `y` erased are precisely the `y`-absent
edge bases. Every other coordinate therefore has edge-base degree

* 7, if it is in `A intersection C`;
* 4, if it is in exactly one of `A,C`;
* 0, if it is outside their union.

In particular no other coordinate has edge-base degree 3. This
contradicts `j_z=3`, and proves `r>=8`.

For `r>=8`, the local bound excludes `j_y<=3` at both other tight
columns. A directional minimizer that is not tight has `delta>=2` and
`j>=2`. Therefore every possible minimizer has `delta+j>=4`, so
`d>=4` and

\[
r\ge2d+1\ge9,\qquad r-d-1\ge4.
\]

## A dichotomy with a near-tight column

Still suppose there are exactly three tight columns, but now allow
columns of degree `t-1`. For each tight direction `x`, either it has
at least nine complete edges (and at least four residual edges), or
there is a point `w` of degree `t-1` such that `j_w=2` and a basis member
contains both `x,w`.

It remains only to check `r=7,8`, because the seven-edge result is
already proved. In both cases `d=3`. For `r=8`, the local bound rules
out `j=3` at another tight point, so every directional minimizer has
`delta=1,j=2`. For `r=7`, there are at least two projected maxima.
They cannot both be the other tight points with `j=3`, by the seven-row
equality classification above. Hence one again has `delta=1,j=2`.

In the stable family a column of degree `t-1` cannot be a leaf: a leaf
loses at least five occurrences relative to its center, whose degree is
at most `t`. Thus `w` is maximal under inclusion. If no basis member
contained `x,w`, the local lemma applied with `a=j_w=2` would give
`r<=4`, a contradiction. This proves the dichotomy.

## Verification scope

`check_tight_edge_lemma.py` checks the intersection-closure step and the
seven-row classification over all small union-closed input families
in its stated ranges. It also exhaustively checks the stabilizer
obstruction at `j_y=2` for edge-base families of five and six rows on
at most four points and all four-vertex graphs without disjoint edges.
The proof above is dimension-independent; the
finite checks supplement it and do not establish an exclusion at 151
members.

The exact-three condition is substantive. With more tight columns a
basis member can contain a pair, and the join-stability argument need
not apply to that pair.

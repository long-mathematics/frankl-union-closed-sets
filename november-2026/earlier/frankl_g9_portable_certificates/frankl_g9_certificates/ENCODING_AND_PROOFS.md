# Exact compact searches for a first Frankl counterexample

This directory contains two exact finite encodings. Neither is a proof of
Frankl. A timeout has status `unknown` and excludes no case. SAT models are
replayed by direct integer-set operations, including all pairwise unions.

## 1. Normalized minimum counterexample

Write `m` for the number of members, `n` for the number of ground points, and
`g` for the number of nonzero join-irreducible members.

A globally smallest counterexample, with ground size minimized next, can be
assumed to contain the empty set. If it did not, replace an inclusion-minimal
member by the empty set: closure is preserved and frequencies only decrease.
Its member count is odd, since deleting an inclusion-minimal member from an
even counterexample preserves strict rarity. Thus write `m=2r+1`; all point
frequencies are at most `r`, and call a point critical when its frequency is `r`.

The initial first possible shell was `m=51,n=13`, using the published ground
size and member-count results assembled by the parent investigation. Those
external bounds are not re-proved by these programs.

The optional `minimum` and `first_shell` cuts in the row model use the
independently audited invariants from the parent investigation. They are not
assumptions for arbitrary union-closed families. In particular, the saved row
run uses at least five critical points, at least three internal cube edges per
point, and a critical partner with codegree `n-1` for every critical point.

## 2. An elementary generator-incidence bound

Let `d_x` be the number of generators containing a ground point `x`. Every
member avoiding `x` is generated using only the `g-d_x` generators avoiding
`x`. Consequently

    m - f_x <= 2^(g-d_x).

If every frequency is at most `a`, then

    d_x <= g - ceil(log2(m-a)).

This requires no probability or approximate calculation. The programs compute
the ceiling logarithm using integer bit lengths.

At `m=51,a=25`, this gives `d_x <= g-5`. Therefore:

* `g<=5` is impossible by the same inequality.
* `g=6` forces all generators pairwise disjoint, which would give exactly
  `2^6=64` different unions rather than 51.
* `g=7` forces maximum generator incidence degree two. Knill's theorem
  proves Frankl for that class.
* The initially first unexcluded generator count was `g=8`, with every `d_x<=3`; Section 7 now excludes it analytically.

The primary source for the degree-two theorem is Emanuel Knill,
*Graph Generated Union-closed Families of Sets*,
https://arxiv.org/pdf/math/9409215 . The PDF abstract has the non-strict
abundance inequality `>=1/2`; the HTML abstract's strict sign is a typo.
More generally, combining the incidence bound and Knill gives
`g >= 3 + ceil(log2(m-a))` for a counterexample.

A separate upper bound in the normalized first shell is `g<=m-n-2=36`:
the empty set, the top set, and the `n` distinct nonempty maximal-absent
crown rows are all nongenerators. Thus an exhaustive search over generator
counts would still have to handle all counts from 8 through 36. A computation
at `g=8` alone is only one subcase.

## 3. Row and generator SMT encoding

`compact_z3.py` represents `m` distinct rows as `n`-bit vectors. Rows are
ordered by cardinality, then by unsigned integer value. Frequencies are sorted
nondecreasingly; within a frequency class the columns are lexicographically
sorted. These symmetry reductions are valid simultaneously: choose a
lexicographically least row matrix after rank-sorting among all permitted
column relabelings. A column inversion inside a frequency class would reduce
this matrix after re-sorting its rows, a contradiction.

There are exactly `g` selected generator rows. A selected row `G` is required
to have a ground coordinate present in `G` but absent from every proper member
contained in `G`. This is equivalent to join irreducibility: the union of all
proper members below `G` is a proper subset precisely when such a coordinate
exists.

Every other nonempty row must be the union of two earlier rows. Induction on
row rank therefore expresses every row as a union of selected generators.
The model enforces closure under each selected generator and each row. These
`g*m` unions imply all `m*m` unions, by repeatedly adjoining the generators
that generate the second member. Conversely every finite union-closed family
with exactly `g` nonzero join-irreducibles has such a representation.

Array-selected row indices are bounded whenever they are semantically used.
The bit-vector widths are chosen to hold all row and column sums without
modular overflow. `verify_model.py` independently checks distinctness, every
pairwise union, the true join-irreducibles, generator regeneration, frequencies,
and every recorded optional cut.

## 4. Dual incidence-type encoding

`dual_types_sat.py` is substantially smaller at the structural level. Label
`g` original generators by `[g]`. A ground point has a nonempty incidence type

    T = {i : generator i contains this ground point}.

Distinct ground points in a separating representation have distinct types.
At `m=51,g=8`, only types of size at most three are possible, so there are
`8+28+56=92` possible types. Exactly `n=13` are selected. Let `H` be the
selected types and let

    D = {union Q : Q subset H}

include the empty union. The Boolean variable `X_T` selects a type, while
`Y_U` states that `U` is in `D`.

Exact membership requires only the covering condition

    Y_U iff every i in U belongs to some selected T contained in U.

The empty-set condition is vacuous. The code encodes this equivalence in both
directions, not merely the implication needed for closure. This prevents
arbitrary extra members from entering the model.

For `U in D`, define an original set

    R_U = {T in H : T is not contained in U}.

These sets are pairwise distinct. If `U\V` contains `i`, some selected
`T<=U` contains `i`, since `U` is a union of selected types. Then `T<=U` but
`T` is not contained in `V`, which distinguishes `R_U` and `R_V`.

Let `c(W)` be the union of all selected types contained in `W`. Then

    R_U union R_V = R_c(U intersection V).

Indeed a selected type is contained in `c(U intersection V)` exactly when
it is contained in both `U` and `V`. Thus the original sets are union-closed.
They are also exactly the unions of the original generators

    G_i = {T in H : i in T}.

For any subset `S` of generator indices, its union is
`R_c([g]\S)`. Conversely `R_U` is generated by the indices outside `U`.
Consequently the map is an exact bijection, and

    |original family| = |D|,
    frequency of point T = |D| - |{U in D : T<=U}|.

The counterexample conditions are therefore exactly

    sum_U Y_U = m,
    sum_T X_T = n,
    X_T -> sum_{U containing T} Y_U >= m-a.

The encoding permits redundant original generators. This enlarges the
representation class without creating false counterexamples: every SAT
assignment still produces an actual original union-closed family and is
replayed directly. A family with exactly `g` generators is certainly included.

### Optional valid reductions

* Every original generator is nonempty: selected types cover `[g]`.
* Minimum nonempty member size `s`: it is enough to require every original
  generator to have at least `s` points, since every member is their union.
* Essential original coordinates: every selected type must be a true
  join-irreducible of `D`. Equivalently, it contains a point absent from every
  other selected proper type contained in it. Removing a redundant type would
  leave `D` unchanged, hence leave the original family size unchanged after
  deleting the corresponding ground coordinate. This is excluded in a ground
  minimal counterexample.
* At least `c` critical coordinates: introduce flags implying `X_T` and
  principal-filter size exactly `m-a`; require at least `c` flags. The flags
  need not mark every critical coordinate for this condition to be exact.
* A fixed selected triple `{0,1,2}`: when the incidence cap is three, Knill
  guarantees a counterexample has some degree-three point; relabeling the
  original generators sends its type to this triple. This is a genuine
  symmetry choice, not an equal-frequency assumption.

## 5. Further singleton-type critical obstruction

In a reduced counterexample with `m=2r+1` and no nonempty member of size at
most two, a critical point cannot have incidence degree one.

Suppose its selected type is `{i}`. Its principal filter in `D` has `r+1`
members, while `r` members avoid `i`. Adding the singleton `{i}` injects the
latter into the former, leaving exactly one unpaired containing member. Any
other selected irreducible type `T` containing `i` must be unpaired: otherwise
`T\{i}` is in `D`, making `T=(T\{i}) union {i}` reducible. Hence at most one
other selected type contains `i`. The original generator `G_i` therefore has
size at most two, a contradiction.

More generally, for a singleton-type point of frequency `f`, the same proof
gives `|G_i| <= m-2f+1`. This observation was derived after the first bounded
SAT run was launched and is not a clause in that saved run.

## 6. Reproducibility and reported scope

The SMT SAT sanity case `m4,n3,g2,cap3` returned the family `{0,1,6,7}` and was
independently replayed. The SMT rare case `m7,n3,g3` returned UNSAT.

The dual SAT sanity case `m4,n3,g2,cap3` selected all three nonempty types and
returned original rows `{0,5,6,7}`, with frequencies `(2,2,3)`. Its replay
checked all 16 unions. The dual rare sanity case `m7,n3,g3` returned UNSAT; its
CNF and DRAT output are saved. The DRAT file has not been independently checked
by an external proof checker, so it is not presented as a checked certificate.

The first substantive row run was:

```
python compact_z3.py --m 51 --n 13 --g 8 --minimum --first-shell \
  --min-size 3 --timeout-ms 60000 --output m51_n13_g8_s3_60s.json \
  --smt2 m51_n13_g8_s3.smt2
```

It returned `unknown: timeout` after 60.42 seconds. It excludes no family.

The dual run has a supervised wall-time limit. If the child exceeds the limit,
it is terminated and the result records `unknown: wall_time_limit`; this is
never called UNSAT. If it reports SAT, all unions and frequencies are checked
without consulting the clauses or auxiliaries. If it reports UNSAT, its DRAT
proof is written when available, but is explicitly marked unchecked until an
independent checker is run.

## 7. Further analytic compression: intersections of maximal filters

The following argument was obtained after launching the first searches and
has been independently checked by the parent investigation. It does not use
the tight-case critical partner graph.

Assume the selected incidence types `H` are distinct, their generated union
family is `D`, and the original family is a strict counterexample. Let `T,R`
be two distinct inclusion-maximal selected types. No other selected type
contains either of them. The other `n-2` selected types, together with the
empty member of `D`, therefore lie outside their two principal filters. With
`M=|D|` and original frequency cap `a=floor((M-1)/2)`,

    |up(T) intersection up(R)|
        >= 2(M-a) - (M-(n-1))
        >= n.

Every member of this intersection is a superset of `T union R` in `[g]`.
Consequently, with `ell=ceil(log2 n)`,

    |T union R| <= g-ell.                                    (7.1)

There must be at least two maximal types: a unique maximal type would contain
all selected types and, because they cover `[g]`, would equal `[g]`. Its
principal filter would then have only one member, violating strict rarity.

Let `h` be the largest selected-type size and choose a type `T0` of size `h`.
Every selected type lies in a maximal one. Equation (7.1) implies that every
selected type has at most `g-ell-h` indices outside `T0`; this bound is
nonnegative because a second maximal type exists. If every nonempty original
member has size at least `s`, each of the `g-h` original generators outside
`T0` contains at least `s` selected types. Counting the same incidences by
selected type, noting that `T0` itself contributes zero, gives

    s(g-h) <= (n-1)(g-ell-h).

For `n-1>s` this yields the integer bound

    g-h >= ceil((n-1)ell/(n-1-s)).                            (7.2)

At `n=13,s=3`, the right side is six. Thus a counterexample represented by
nine generators has maximum incidence degree at most three, and a
counterexample represented by eight generators has maximum degree at most
two, excluded by Knill. The nine-generator type universe therefore has only
`9+36+84=129` types, rather than the 255 types allowed by the initial
member-count bound alone.

A direct eight-generator specialization may be easier to read. A selected
triple `T0` exists by Knill and the initial degree cap. Equation (7.1) says
every other selected type has at most one index outside `T0`. The five
outside generators each contain at least three selected types. These require
at least fifteen distinct types, in addition to `T0`: `n>=16`, contradicting
`n=13`.

Combining (7.2) with the independently audited `M>=4n+3` bound and the known
support threshold `n>=13` gives `g>=9` for a globally member-minimal
counterexample. Indeed `g<=8` and Knill imply `M<=63`; then `13<=n<=15`, and
(7.2) with `s=3` gives `h<=g-6<=2`, again contradicting Knill. This last
statement concerns a globally member-minimal counterexample, not an arbitrary
family in a class chosen by generator count.

## 8. Essential-coordinate condition in the dual encoding

For clarity, the optional irreducible-type condition has a precise
minimality justification. Remove one selected type `T` and let
`H'=H\{T}`. The original ground-coordinate deletion gives the union family
generated by the projected original generators. Its member count equals
`|union-closure(H')|`, by the same bijection proved in Section 4. If `T` is a
union of other selected types, that dual union closure is still `D`, so the
original projection has exactly `M` distinct members. All remaining
coordinate frequencies are unchanged. This is a counterexample on fewer
ground points, contradicting support minimality. Therefore every selected
type is irreducible in the dual union family. Conversely, a selected type is
reducible precisely when it is the union of selected proper types below it;
the private-point clauses encode exactly the negation of that condition.

This argument does not require the listed original generators to be
irredundant. Generator redundancy is explicitly permitted by the dual model,
while every SAT assignment is still replayed as an actual union-closed family.

## 9. Minimum generator size in the next case

For `g=9,n=13,h<=3`, the original minimum nonempty member size cannot be at
least four. If all nine original generators had size at least four, equality
would hold in (7.2)'s incidence inequality for every selected triple `T0`:

    4(9-3) = 12(9-4-3) = 24.

Every other selected type must consequently have exactly two indices outside
`T0`. In particular any two selected triples meet in exactly one index.
If there are `r` selected triples, the total incidence count is at most
`2*13+r`, while it is at least `9*4=36`; thus `r>=10`. But the Gram matrix of
these triple incidence vectors is `2 I_r + J_r`, which has rank `r`, and the
vectors lie in dimension nine. Therefore `r<=9`, a contradiction. Some
original generator has size exactly three.

Care is required with symmetry choices. A fixed selected triple `{0,1,2}`
can be combined with an existential size-three-generator condition. It
cannot automatically be combined with `|G_0|=3`: the size-three generator
might lie outside every selected triple. The current fixed-triple symmetry
is retained without that unjustified extra restriction.

## 10. Actual bounded computational results

* `m51,n13,g8`: the dual solver returned UNSAT in 82.44 seconds. The exact
  CNF has 140,951 variables and 291,285 clauses. The source snapshot is
  `dual_types_sat_m51_snapshot.py`.
* Its saved DRAT proof was independently verified by `drat-trim` in 79.93
  seconds. The checker reports 314,187 core lemmas, 27,422,900 resolution steps,
  and zero RAT lemmas. The log is `dual_m51_n13_g8_drat_check.log`.
* `m55,n13,g8`: the dual solver returned UNSAT in 39.73 seconds. The exact
  CNF has 140,543 variables and 290,473 clauses. It uses only the general
  at-least-three-critical condition, not any tight-case partner graph cut.
  The source snapshot is `dual_types_sat_m55_g8_snapshot.py`. Its DRAT proof
  was independently VERIFIED by drat-trim in31.59 seconds.
* The `m55,n13,g9` run used (7.2) to restrict incidence types to size at most
  three (129 structural types, 543,845 CNF variables, 1,114,347 clauses).
  It returned UNKNOWN at its180-second wall-time deadline; no g9 case is
  excluded by this run.

The analytic argument in Section 7 independently explains both
8-generator UNSAT results. The SAT checks are useful regression certificates,
not a substitute for the scope and proof of the reductions.

## 11. Exact original-generator irreducibility in the type model

The six pair cases enforce exactly nine actual original generators, rather
than permit a redundant list. This has a short selector-only encoding.
Let `D[j,i]` mean that some selected type contains `j` but not `i`, equivalently
`G_j` is not a subset of `G_i`. For each `i`, require a selected type `T`
containing `i` such that `D[j,i]` holds for every other `j in T`.

Then every generator properly below `G_i` omits the original point whose
type is `T`. Every proper family member below `G_i`, being generated by such
generators, also omits it. Thus `G_i` is genuinely irreducible. The condition
also excludes equal generators: if `G_i=G_j`, every selected type containing
`i` contains `j`, but `D[j,i]` is false. Conversely every list of distinct
actual irreducibles has the required private-point witness. As all members
are generated by the list, no further irreducibles can exist.

It is consequently valid to impose the minimum-counterexample pair-deletion
condition directly: for every two original generator indices `i,j`, some
critical selected type is disjoint from `{i,j}`.

## 12. Strong next-shell maximal-type and pair reductions

The analytic dossiers in the parent `round4/invariants/` directory prove the
following additional necessary conditions for `M=55,n=13,g=9`. Their proofs
were independently audited before the corresponding solver clauses were
added.

* There exists a critical point whose residual column meets every undominated
  residual column, and some second critical point with residual intersection
  exactly one. Their full codegree is thirteen.
* Undominated points correspond exactly to maximal selected incidence types.
  There is at most one noncritical maximal type. Maximal types have principal
  filter sizes 28, 29, or 30; all but at most one have size 28. Nonmaximal
  selected types have principal-filter size at least 31, from the strict
  domination frequency gap of at least three.
* For `g=9`, at least seven selected types are maximal, and at least six are
  critical. Earlier independently justified weaker profiles required five
  maximal and four critical types; some saved UNSAT cases use these weaker
  conditions, which is sufficient for their conclusions.

A critical point has type size two or three. The degree-three cap was proved
in Section 7. A critical singleton type is excluded by Section 5. Critical
maximal types are distinct and incomparable. Two triples must intersect,
by the maximal-filter intersection bound.

For two critical types `T,R`, residual intersection one is equivalent to

    |{U in D : T union R <= U}| = 14.

Up to a relabeling of the nine generator indices and interchange of the two
critical points, there are exactly six possibilities:

| Type sizes | Intersection size | Canonical type masks |
|---|---:|---|
| 2,2 | 0 | 3,12 |
| 2,2 | 1 | 3,5 |
| 2,3 | 0 | 3,28 |
| 2,3 | 1 | 3,13 |
| 3,3 | 1 | 7,25 |
| 3,3 | 2 | 7,11 |

A pair with type sizes two and three and intersection two would be contained,
contradicting critical maximality. Two disjoint triples violate the maximal
union bound. These observations establish exhaustion of the six cases.

The pair cases do **not** simultaneously fix an independent selected triple.
They require a triple to exist, and require some original generator to have
size exactly three, without tying that generator to a fixed label. Thus the
canonical pair choice introduces no incompatible symmetry assumption.

The complete frozen implementation for the final cases is
`dual_types_sat_pair_batch2_snapshot.py`; its mathematical semantics received
an independent code audit by the incidence agent. The standard-library
`verify_dual_model.py` independently verifies any SAT output by direct union
enumeration and checks all optional cuts.

## 13. Final six-case results and precise residual claim

| Type sizes | Intersection | Solver result | Solve time | Min critical/maximal |
|---|---:|---|---:|---:|
| 2,2 | 0 | UNKNOWN at wall limit | 90 s limit | 6 / 7 |
| 2,2 | 1 | UNKNOWN at wall limit | 90 s limit | 6 / 7 |
| 2,3 | 0 | UNSAT, independently verified | 33.76 s | 4 / 5 |
| 2,3 | 1 | UNSAT, independently verified | 25.37 s | 4 / 5 |
| 3,3 | 1 | UNSAT, independently verified | 25.57 s | 6 / 7 |
| 3,3 | 2 | UNSAT, independently verified | 21.29 s | 4 / 5 |

These times are elapsed solver times; two independent workers were generally
used concurrently. A preliminary three-worker run killed one worker with
signal nine; that run was recorded as an error and was superseded by a
completed stronger run. No error or timeout was counted as an exclusion.

All four substantive UNSAT proofs were independently checked by drat-trim.
The final machine-readable record is `six_case_manifest.json`, containing
CNF hashes, cut profiles, source hash, checker revision, and proof-verification
status. Trimmed DRAT proofs are produced and separately checked for portable
replay. The raw and trimmed checks use the exact saved DIMACS input.

The resulting rigorous conditional restriction is:

> In any lexicographically minimum-(M,n) counterexample with M=55,n=13 and
> exactly nine irreducible generators, every pair of critical points whose
> residual columns intersect in one row has generator-incidence degree two
> at both points.

In particular, the critical isolated endpoint provided by the analytic
next-shell theorem must have incidence degree two. The two remaining pair
classes have not been excluded. There is no claimed exclusion of all
nine-generator cases, no exclusion of all 55-member families, and no full
proof or counterexample to Frankl.

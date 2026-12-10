# Independent mathematical audit of the critical-pair CNF

Audited source: `round4/compact_solver/dual_types_sat_pair_batch2_snapshot.py`.

SHA-256:

```text
b44e8668a5a89a63f66f7fb730b84b1c277cfc5193fab1fbaef65da835b722d9
```

This is an audit of the encoding and the scope of its reductions. It is separate from checking a DRAT proof against a saved CNF, and does not convert a timeout into an exclusion.

## Exact representation

`X[T]` selects a nonempty generator-incidence type and `Y[U]` asserts that `U` belongs to their dual union closure. Each coverage flag is equivalent to the disjunction of selected types contained in `U` that cover the given index. The clauses make `Y[U]` equivalent to the conjunction of those coverage flags. `Y[0]` is asserted separately. Thus the program encodes the entire generated dual family, without permitting missing or gratuitous dual members.

The original family contains one row for each dual member, with coordinate `T` present precisely when `T` is not contained in that member. Consequently, at `M=55`, a selected coordinate is rare exactly when its principal filter has at least `28` members. The lower-bound direction in the code is correct.

## Irreducibility conditions

For each selected type `T`, the optional dual private-index clauses choose an index in `T` absent from every selected proper subtype. This is equivalent to `T` being irreducible in the dual union family. Its justification requires minimum original support after minimum member count.

For original generators, `differences[j,i]` is equivalent to the existence of a selected type containing `j` but not `i`, namely `G_j` not being contained in `G_i`. An original generator witness chooses a selected point `T` in `G_i` and requires `G_j` not to be contained in `G_i` whenever another index `j` is also in `T`. Thus this point is absent from every other generator below `G_i`. This is exactly the irreducibility witness needed to prevent `G_i` from being a union of other proper generators; it also excludes duplicate generators. Conversely, an actual irreducible generator has such a witness. The clauses therefore preserve every representation by the distinct actual original irreducibles.

With those clauses enabled, the pair-deletion clauses correctly require every pair of original irreducibles to omit a common critical coordinate.

## Critical and maximal flags

A critical flag implies selection and a filter upper bound of `28`; the general lower bound is already `28`. It also forbids selected strict supertypes, as equal maximum-frequency coordinates are undominated in a separating counterexample.

The maximal flags are equivalent to a selected type having no selected strict supertype. In the first-shell block, the exception flag is equivalent to being maximal without a critical flag. Its filter lower bound of `29`, together with the critical upper bound `28`, prevents an actual critical maximal type from being falsely marked exceptional. The flags are therefore exact within this block.

The first-shell reductions are encoded correctly:

- Every maximal selected type has filter size between `28` and `30`.
- At most one maximal type is noncritical.
- Every nonmaximal type has filter at least `31`.

The last statement uses the coordinate-projection domination gap of at least three, and therefore requires minimum support. The first two use the all-undominated residual graph theorem and the `M=4n+3` specialization.

## Critical-pair condition and symmetry

For two critical coordinates `T,R`, let `J` be the size of their common dual principal filter. Their full original codegree is

```math
55-28-28+J=J-1.
```

The certified first-shell witness pair has residual codegree one and common crown degree `n-1=12`, so its full codegree is `13`. Hence `J=14=n+1`, exactly the code's equality bound.

Critical types are maximal, have sizes two or three, and their union has size at most five. Up to swapping the two coordinates and relabeling the nine original generators, the six cases are exactly:

| Sizes | Intersection size | Canonical masks |
|---|---:|---|
| 2,2 | 0 | `3,12` |
| 2,2 | 1 | `3,5` |
| 2,3 | 0 | `3,28` |
| 2,3 | 1 | `3,13` |
| 3,3 | 1 | `7,25` |
| 3,3 | 2 | `7,11` |

Intersection size two in the `2,3` case would make the smaller type nonmaximal; intersection size zero in the `3,3` case violates the union-size bound. The remaining omitted cases are equality of the two types.

The saved cases have `fix_triple=False` and require a triple existentially. They also require a size-three original generator existentially, without attaching that condition to a generator index fixed by the canonical pair. Thus the reductions are compatible under a single generator relabeling.

## Audit conclusion and limits

No incorrect clause direction, unsupported symmetry restriction, or missing minimality hypothesis was found in the inspected snapshot. The minimum critical-count and maximal-type-count parameters must be tied to the corresponding separately proved bounds; the stronger bounds of six and seven have also been independently audited in this collaboration.

Any exclusion still requires a completed UNSAT result, verification of its proof against its exact saved CNF, and retention of all six case scopes. A verified subset of the six cases is not a nine-generator exclusion. The encoding concerns the globally smallest counterexample in the `M=55,n=13,g=9` shell, with support minimized next; it does not exclude all union-closed families with nine generators, larger shells, or Frankl counterexamples in general.


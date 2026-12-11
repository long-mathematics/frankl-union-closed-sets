# At least 151 members on at most sixteen points

**Every union-closed family with nonempty union, at most sixteen distinct nonzero incidence columns, and at most 150 members has a point in at least half its members.** This computer-verified bound uses the reproduced fourteen-point theorem and the earlier finite-size exclusions. The new calculations exclude exactly 143, 145 and 147 members on sixteen points. [Earlier bound through 142](../grouped-cones/sixteen141/README.md) · [149-member verification](../sixteen149/README.md) · [Fifteen-point bound](../../fifteen/README.md)

## Which cases were checked

Let $m$ count the members, including the empty set if present. Identifying points with the same incidence column preserves the distinct members and the frequencies of retained points. There are 227 possible compressed column orders on sixteen points. The overlap theorem forces all triples to be pairwise disjoint at the sizes considered, so zero through five triples exhaust the possibilities. [Normalization and rank model](../../rank-entropy/rank.tex) · [Overlap theorem](../../fourteen/context/frankl_restrictions.md)

| Members $m$ | Maximum point frequency in a strict counterexample | Residual members $L=m-18$ | Maximum residual frequency of a center / leaf |
| ---: | ---: | ---: | ---: |
| 143 | 71 | 125 | 55 / 51 |
| 145 | 72 | 127 | 56 / 52 |
| 147 | 73 | 129 | 57 / 53 |

For each size the models use its own $L$, degree caps and entropy bound. The **74 four-set inequalities** can be reused because they count subsets and forced unions *inside one output member*. Marks of size at most seven are impossible throughout: even allowing five triples, a seven-point mark could contain at most $1+5+64=70$ family members. All rows omitting its point lie in that mark, and there are at least 72 such rows. Consequently every input of ranks three through seven is residual. [Inequality derivation and two enumerations](../sixteen149/README.md#how-the-four-set-counts-transfer)

- **Zero triples.** The large-star cutoff eliminates 41 orders. For the 167 orders indexed 41 through 207 we first test groups, splitting them when necessary. For each successful group the checker independently verifies the common marked-pair counts used in its positive-semidefinite constraints. The remaining 19 orders each have a fixed-order test. These models cover the entire four-set count range at their size. [Group inventory](zero.json.gz) · [Coverage checker](check_zero.py) · [Nineteen fixed orders](zero-high/README.md)
- **One triple.** Its three points must be isolated in the compressed column order. Let $d_0$ count disjoint rows, including the empty set, so $d_0\ge30$. If a point of the triple had a leaf, closure and stable compression would produce at least $2d_0$ rows containing the triple. Summing its three point frequencies gives $m+3d_0\le3(m-1)/2$, impossible even at 147. The omission and isolation tests leave 89 of 227 orders per size. Models counting exterior traces of the unique triple cover those 89. [One-triple models and coverage](one-triple/README.md) · [Disjoint-row bound](../../fourteen/context/frankl_restrictions.md)
- **Two through five triples.** Rank, entropy and disjoint-triple completion inequalities exclude all twelve size and triple-count combinations over every order. Gurobi 14.0.0 selected the nine new price lists. Python replays all twelve contradictions with integer arithmetic. [Certificates and independent checker](multiple/README.md)

MOSEK 12.0.1 and COPT 8.0.7 supplied floating-point conic infeasibility verdicts, using one solver thread per run. Coverage checkers require an explicit infeasibility verdict for each numerical exclusion. The archived input hashes allow reconstruction of the exact files that were solved. [New verification entry point](check.py)

## Shorter checks

The one-triple branch at each size can also be verified by splitting only on the size of the largest member disjoint from the triple. At 147 members this replaces 53 successful conic models with six cases, independently of the column order. For two through five triples, four archived price lists from the 149-member computation suffice for every odd size from 135 to 149 once the pair-count bounds are sharpened. Other integer inequalities screen orders and four-set placements before a solver starts. [Proofs, measured reductions and replay](structure/README.md)

## From the three odd sizes to the bound

A counterexample on at most sixteen points was already known to have at least 143 members. For any $m$ tested here, a smaller-ground projection or subfamily of that projection has at most fifteen points and at most 147 members. The earlier fifteen-point bound of 153 and the theorem through fourteen points therefore supply the smaller-ground hypothesis in the rank and entropy proof. If introducing the empty set by replacing a minimal member, or subsequently compressing, merged columns, the result would itself be a smaller-ground counterexample of the same size. Thus the fixed-size models apply to any strict failure at the specified sizes. [Fixed-size normalization argument](../sixteen149/README.md#the-148--149--and-150-member-cases-on-at-most-sixteen-points) · [Rank and entropy proof](../../rank-entropy/rank.tex)

A failure at even size $2h$ would have maximum point frequency at most $h-1$. Deleting an inclusion-minimal member preserves union closure and does not increase any frequency, giving a failure at size $2h-1$ on at most the same number of points. Therefore the three new odd exclusions cover 144, 146 and 148 as well. The earlier 149-member computation covers 149 and 150. Equivalently, any counterexample with at most 150 members would require **at least seventeen distinct nonzero incidence columns**. At seventeen points the methods also exclude 141 members, giving a lower bound of 143 on at most seventeen points. The [141-member](../universal143/README.md), [143-member](../universal145/README.md) and [145-member](../universal147/README.md) exclusions give a universal lower bound of 147. The [147-member exclusion](../universal147/higher/README.md) raises it to 149. [Seventeen-point verification](seventeen141/README.md) · [Complete universal 151 verification](../universal151/README.md)

## Reproduction

Run the commands from this directory with Python assertions enabled. The default checks the local enumerations, exact certificates and numerical coverage inventories. It uses the Python standard library and a C++17 compiler. The second command also regenerates the conic inputs with MOSEK Fusion and compares their SHA-256 digests. Add `--previous` to include the earlier 141- and 149-member checks.

```sh
python3 -B check.py
python -B check.py --rebuild
python -B check.py --compact --rebuild
```

The compact route uses exact packing for 10 whole zero-triple groups, integer cube certificates for one triple, and four common price lists for two through five triples. With `--rebuild` it regenerates 135 numerical inputs across the three new sizes. The original route regenerates 280. In both cases the four-set enumerations and all 18 size/triple-count combinations are checked.

# Sixteen points and 149 members

**The four-set union counts extend to every normalized column order. Together with the triple calculations, they exclude the entire 16-point, 149-member case by computer verification.** The numerical parts use MOSEK 12.0.1 and COPT 8.0.7 with one solver thread per run. At one triple, both solvers independently excluded 70 of the 87 orders that needed a numerical check. The multiple-triple exclusions use integer certificates. [Coverage checker](check.py) · [Frontier of the universal bound](../README.md)

| Number of triples | Coverage |
| --- | --- |
| 0 | Of 227 orders, 41 have an impossible marked omission, 10 give an integer presolve contradiction, and 158 give an infeasible conic model over the full four-set count range. Seventeen further orders are excluded using count intervals and, where needed, the placement of a four-set. Seven earlier integer certificates cover the remaining two-dimer order. [Unrestricted records](zero.json.gz) · [Seventeen orders](fixed-orders/README.md) · [Two-dimer certificates](../marked/stress149/union-counts/README.md) |
| 1 | The triple consists of three isolated points. Together with the omission bound this leaves 89 orders. Integer presolve excludes two, and conic models exclude all 87 others. [Isolation lemma, inputs and coverage](one-triple/README.md) |
| 2, 3, 4 | Integer certificates with 434, 520 and 560 positive multipliers, respectively, cover all column orders. [Triple profiles, trace inequalities and certificates](multiple/README.md) |
| 5 | The original fixed-rank certificate covers every column order. Six disjoint triples would need 18 points. [Archive](../rank-certificates.json.gz) · [Disjointness theorem](../../fourteen/context/frankl_restrictions.md) |

## How the four-set counts transfer

For a member $U$ of size $u$, let $k$ be the number of its four-set members and let $p$ count unordered pairs of distinct four-sets whose union is $U$. When $u=5,6,7$, enumerate the possible four-set collections and record $k$, $p$ and the numbers of proper five- and six-sets their unions force. This enumeration uses only the four-sets inside $U$. Additional triples, four-sets elsewhere, and the ambient column order preserve its inequalities. The two implementations agree on all 885 profiles. [Enumeration and local capacity assumptions](../marked/stress149/union-counts/README.md)

The actual numbers of proper five- and six-set members lie between the generated counts and the corresponding local caps. For every enumerated profile the checker tests the corners of that interval or rectangle. It verifies 5 integer supporting inequalities at output size five, 12 at size six and 56 at size seven. At size eight, a four-set has only one possible partner disjoint from it inside $U$, giving $2p\le k$. This yields **74 inequalities** that can be added directly to the rank model. [Integer coefficients](facets.json) · [Profile and inequality checker](check_facets.py)

To sum over outputs of a given size, $2p$ contributes the ordered count $Y_{4,4,u}$. The number of incidences of a residual $a$-set contained in a $u$-set is $Y_{a,u,u}+W_{a,u,u}$, including marked outputs. Every member of ranks three through seven is residual. Indeed, the largest row avoiding a point contains at least 75 family members as subsets. A seven-point row could contain at most the empty set, five triples and the 64 subsets of ranks four through seven, or 70 in total. This also rules out 41 orders whose largest star has at least nine points. [Rank and mark definitions](../../rank-entropy/rank.tex) · [Generalized model rows](local.py)

In a triple-free order the residual family has 131 members. If $q$ of them have size four, then $\sum_u Y_{a,4,u}=qF_a$ at each residual rank $a$. Narrowing an interval for $q$ therefore strengthens the pair counts too. In the few cases that require a specified four-set, the checker enumerates all its eligible placements, and uses a placement exclusion only for the counts where it was established. [Order coverage](check_zero.py) · [Placement argument](fixed-orders/README.md)

## The 148-, 149- and 150-member cases on at most sixteen points

At 149 members, the computation excludes **every** counterexample on at most sixteen points. Using the reproduced theorem through fourteen points and the earlier fifteen-point size bound, every family with at most 149 members on at most fifteen points satisfies Frankl’s conjecture. Thus a hypothetical failure has sixteen distinct nonzero columns. If the empty set is absent, replace an inclusion-minimal member by it. This preserves closure and size and can only lower frequencies. Apply the usual compression until stable. If either operation lost a distinct nonzero column, identifying equal columns and dropping unused points would give a fifteen-point failure of the same size. [Fifteen-point integer certificates](../../fifteen/integer-ranks/README.md) · [Compression and projection proof](../../rank-entropy/rank.tex)

Set $t=74$. Strict failure gives $f_i\le t$ for every point. The two-residual-edge proof uses the nonnegative differences $t-f_i$ and Frankl’s inequality for subfamilies of a one-coordinate projection. Each such family has at most fifteen points and at most 149 members. The resulting 131 residual rows contain any given point at most 58 times, so at least 73 omit it. The entropy inequality and its correction use this lower bound on omissions and the two edges in each direction. They apply even when all original frequencies are below 74. The disjoint-triple, marked-order, local counting and squared-norm constraints likewise apply at this fixed size. The conclusion uses the numerical conic exclusions recorded above. [Rank and entropy inequalities](../../rank-entropy/rank.tex) · [One-triple hypotheses](one-triple/README.md)

A strict failure at **148** members would have maximum frequency at most 73. Adjoin an inclusion-maximal missing subset of the ground. Union with the new member gives either that member or one of its proper supersets, all already present. The resulting 149 members have maximum frequency at most 74. A strict failure at **150** members would also have maximum frequency at most 74. Removing an inclusion-minimal member preserves closure and yields a 149-member failure. Both operations preserve the ground-size bound. [Pulaj, Raymond and Theis, Proposition 2.1](https://arxiv.org/pdf/1512.00083#page=5)

The odd sizes **143, 145 and 147** remain open on sixteen points. For example, adding two members at size 147 preserves strict failure at 149 only if their intersection avoids every point already of frequency 73. Adding successive maximal missing sets guarantees closure but supplies no such degree bound. The lower bound for a counterexample on at most sixteen points therefore remains 143. [Remaining universal cases](../README.md)

## Reproduction

Run the commands from this directory, with Python assertions enabled. The default uses the Python standard library and a C++17 compiler. It replays the exact certificates, verifies the local enumerations and checks the coverage of the numerical infeasibility records. The second command uses MOSEK Fusion to regenerate the numerical inputs and check their SHA-256 digests. The Rust flag selects the independent labelled enumeration for checking the 74 inequalities. A hash check reproduces the solver input. The floating-point infeasibility verdicts are the numerical portion of the result.

```sh
python3 -B check.py
python -B check.py --rebuild --rust
```

The optional grouped exporter takes a triple count and the zero-based column order indices. For example, `python -B local.py group.cbf 0 223 224 225 --four-counts 21 25` writes a common necessary-condition model for those three orders.

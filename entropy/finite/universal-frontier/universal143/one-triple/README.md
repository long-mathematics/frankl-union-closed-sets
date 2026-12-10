# One triple on 18, 19 or 20 points at 141 members

A normalized smallest 141-member counterexample on any of these three grounds cannot have exactly one triple. The computation covers every compressed column order at once by conditioning on the size of the largest member disjoint from the triple. [Integer certificates](certificates.json.gz) · [Standard-Python checker](check.py)

| Points | Maximal disjoint rank | Exact certificates | Discovery time |
| ---: | ---: | ---: | ---: |
| 18 | 8–15 | 8 | 21.98 s |
| 19 | 8–16 | 9 | 29.74 s |
| 20 | 8–17 | 10 | 39.89 s |

Discovery time includes assembling the models, obtaining LP rays and the discovery-side integer checks on one workstation core.

Let $T$ be the triple and $B$ the union of all members disjoint from $T$. At 141 members the three points of $T$ are isolated centers of distinct stars. A nonempty member meets at least three centers. If a center in $T$ had an exterior leaf, adjoining $T$ to each of the $d_0\ge30$ disjoint rows and then adjoining the leaf would give at least $2d_0$ distinct rows containing $T$. The three point frequencies would sum to at least $141+3d_0$, above $3\cdot70$. Each marked omission row contains at least 71 family members, while a seven-point row can contain at most 66 when there are no singletons or pairs and only one triple. Consequently every marked rank is at least eight. These statements use compression of a smallest counterexample, strict frequency failure, and the disjoint-row bound for a separating family on at least 15 points. [Isolation proof](../../sixteen149/one-triple/README.md) · [Avoidance bounds](../../../fourteen/context/frankl_restrictions.md)

The full-fiber lemma gives all eight members $B\cup P$, $P\subseteq T$. The avoidance bounds and Frankl-complete caps force $8\le |B|\le n-3$. In a compressed family, $B$ is also a union of entire exterior star components. A member containing a leaf contains its center. If $B$ contained a center while missing one of its leaves, stability would allow adjoining that leaf while still avoiding $T$, contradicting the maximality of $B$. The calculation requires only $|B|$ and the eight prescribed members. It separates ordinary omission marks from cube-layer partners, including coincidences at high ranks. [Cube inequalities and overlap accounting](../../sixteen151/one-triple/disjoint-cube/README.md) · [Dimension-parameterized model](../../sixteen151/one-triple/disjoint-cube/cube.py)

The checker reconstructs each rank model with $L=141-n-2$ residual rows. Each integer certificate adds nonnegative multiples of valid linear inequalities. The rank and cube Gram tests use squares of integer linear combinations of harmonic layer vectors. The Shannon tangent rows use rigorously rounded logarithms. Bounding each row or pair count between zero and $141^2$ yields a strict contradiction. Gurobi 14.0.0 selected the multipliers using one CPU thread. Standard Python replays the evidence without a solver or a tolerance. [Rank and entropy inequalities](../../../rank-extension/check.py) · [Integer replay](../../sixteen151/one-triple/disjoint-cube/check.py)

```sh
python3 -B check.py
```

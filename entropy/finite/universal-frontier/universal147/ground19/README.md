# Nineteen points, 145 members and no triples

**Two conic inputs exclude all 188 star orders surviving the exact packing test.** One input covers the 187 orders with a nontrivial star and the other covers the antichain. Both COPT 8.0.7 and MOSEK 12.0.1 report primal infeasibility on each input. These are floating-point decisions. The partition count, packing test and entropy improvement below are checked with integers. [Solver receipts](runs.json.gz) · [Checker](check.py)

Among the 486 partitions with all parts at most 16, an omission mark smaller than eight rules out 41. Such a mark must contain at least 73 members, whereas seven points allow only 65 subsets that are empty or have size at least four. Integer packing eliminates 257 of the 445 eligible orders. Both final cases cover every four-set count from 0 to 124 in a single input. All marks have size at least eight, so outputs of ranks four through six are residual. Their actual numbers of ordered union preimages enter the entropy upper bound. [Packing](../../sixteen151/structure/packing.md) · [Output multiplicities](../output_entropy.py) · [Exporter](ground19.py)

## Revealing a comparable pair first

Let $L=m-n-2$ be the residual family size, $k=(m-1)/2-n$ the residual degree ceiling and $q=L-k$. Let $X,X'$ be independent uniform residual rows and $Z=X\cup X'$. Suppose the stable order has a leaf below a center. Write $c$ and $l$ for their residual degrees. We have $2\le l\le c-4$ and $c\le k$. Each direction has at least two residual edges. All five or more lower endpoints of the full-family edges in the leaf direction contain the center and omit the leaf, while the center appears in one more marked row than the leaf. [Residual edge and degree lemmas](../../../rank-entropy/rank.tex)

Reveal the center and leaf together as the first block $P$. The allowed occupancy patterns form a chain, with counts
$$
x=(L-c,c-l,l).
$$
Union of two patterns is their maximum. Its counts among the $L^2$ ordered pairs are
$$
y=((L-c)^2,(L-l)^2-(L-c)^2,L^2-(L-l)^2).
$$
Thus $L^2H(Z_P)=\sum_i y_i\log(L^2/y_i)$ and $LH(X_P)=\sum_i x_i\log(L/x_i)$ exactly before rounding.

For the remaining coordinates, use the reverse-deletion argument in the rank proof, keeping the two prefix coordinates until last. With $s$ coordinates left and $j$ identifications, the smallest edge count among the $s-2$ free directions is at most $V(L-j)/(s-2)$. The original edge bounds and the lower bound from the preceding deletion still hold while those two directions are reserved. By the time only the two reserved directions remain, there are at most four distinct projected rows. Then $j\ge L-4\ge q$, so the deterministic-absence correction has already stopped. The resulting integer recurrence gives the baseline $B_2$ for this reveal order, in units of $L^2H$. [Original recurrence and logarithm bounds](../../../rank-entropy/verify.py) · [Two-coordinate recurrence](comparable.py)

The scalar two-copy entropy inequality applied to a later coordinate $i$ has baseline coefficient $\varphi(1-d_i/L)$ multiplying its conditional input entropy, where $d_i$ is its residual degree. Each such input entropy is at least $4\log(2)/L$. Indeed, even conditioning on every other bit leaves a balanced two-row fiber for each residual edge in that direction, and at least two such edges exist. Relative to the common coefficient $\varphi q/L$, this contributes at least $4.48(k-d_i)$ in units of $L^2H$. This scalar contribution and the deterministic-absence slack used in $B_2$ are additive. [Shared degree correction](../ground18/entropy_gain.py)

Replace the scalar prefix contribution by its exact union entropy and account separately for later coordinates. If $B$ denotes the old integer entropy bound, the additive improvement above $B+4.48\sum_i(k-d_i)$ is at least
$$
B_2-B+\min_{2\le l\le c-4,\,c\le k}
\left[L^2H(Z_P)-\varphi qL H(X_P)-4.48(2k-c-l)\right].
$$
The subtracted deficit belongs to the two prefix coordinates. On 19 points and 145 members the checker obtains an integer lower bound of **479**. It evaluates the logarithms outward, uses $1.618034>\varphi$ for the subtraction, and rounds the gain down. The common degree deficit is linear in the model variables, since $\sum_i(k-d_i)=nk-\sum_a aF_a$. The antichain receives only that common correction. [Exact calculation](comparable.py)

## Reproduction

Run the first command from this directory to verify the degree gain, packing exclusions, complete order coverage and both solver reports on each hash. The second command also uses MOSEK Fusion to regenerate both CBFs and check their SHA-256 digests. The last command checks the comparable-pair gain by itself.

```sh
python3 -B check.py
python3 -B check.py --rebuild
python3 -B comparable.py 19 145
```

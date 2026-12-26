# Nine possible triple patterns in a normalized minimum on fifteen points

Computer-assisted research draft for independent review, 13 December 2026

Suppose a strict Frankl counterexample exists on at most fifteen points. Minimize the number of members in this class, then apply the [stable normalization](../../../finite203/companions/Frankl-centers.md). Write $m$ for the number of members including the empty set and $N_j$ for the number of members of size $j$.

**Claim.** In this normalization $401\le m\le1511$ with $m$ odd, $N_4\le69$ and $N_3\le4$. If there are four triples they are mutually disjoint. If two triples meet, there is at most one other triple, disjoint from both.

| Triple layer up to permutation | Patterns | Necessary lower bound on $m$ |
|---|---:|---:|
| Zero, one, two or three mutually disjoint triples | 4 | 401 |
| Four mutually disjoint triples | 1 | 467 |
| Two triples meeting in one point, with zero or one more disjoint triple | 2 | 467 |
| Two triples meeting in two points, with zero or one more disjoint triple | 2 | 551 |

These are necessary conditions. The nine patterns represent many potential families. None is known to give a counterexample. The [minimum-five exclusion](../../../finite203/companions/Frankl-minimum-five.md) requires at least one four-set in the first pattern when there are no triples.

## 1. Inputs

The [401-member proof](../../../finite401/README.md) gives the lower bound on arbitrary ground. The fourteen-point theorem and the normalization give fifteen distinct nonzero columns, the empty member and the full ground $V$, no singletons or pairs, and strict failure $2d_i-m\le-1$ at each point $i$ of degree $d_i$. Use $N_{14}\ge12$ from the [center exclusions](../../../finite203/companions/Frankl-four-certificates.md).

The [path argument](../paths/README.md) gives $m\le1519$, $N_3\le5$, and only the following connected components in the intersection graph of triples. Use bit masks on a component's support, with points numbered from zero.

| Symbol | Triples | Support size |
|---|---|---:|
| $P_1$ | 7 | 3 |
| $P_2$ | 7 and 28 | 5 |
| $D_2$ | 7 and 11 | 4 |

The supports of distinct components are disjoint. At three or more components there is at most one component other than $P_1$. The [disjoint-triples argument](../disjoint-triples/README.md) excludes five isolated triples altogether and four isolated triples through 465. Together these inputs leave sixteen patterns.

For an isolated triple $T$, the union $U_T$ of all members disjoint from it contains every other component's support. All eight traces on $T$ occur at $U_T$ by §1 of the disjoint-triples argument. Consequently, with $R$ the points unused by the triples and $x_X$ the indicator of $X$ being a member, we have for each $s\subseteq T$
$$
 \sum_{f\subseteq R} x_{(V\setminus(R\cup T))\cup s\cup f}\ge1.
$$
This relaxation allows a different $f$ for each trace.

For a pair component of support $B$, apply the [intersecting-triples argument](../intersecting-triples/README.md). With exterior $V\setminus B$ every trace occurs for $D_2$. For $P_2$ at least 29 occur, including the empty trace and every trace of size at least three. The corresponding lower bounds on $m$ are 551 and 467.

## 2. Five exclusions using only mean memberships

Relabel a hypothetical family uniformly by all permutations preserving its prescribed triple system. Write $X_S=E x_S$ for the resulting probabilities. In an isolated triple only the trace size matters. For $D_2$ record counts in the common and private parts. For $P_2$ record the common bit and the unordered pair of private counts. Sort identical components and record the count on $R$. These data classify the orbits, since any bijections within the indicated parts and exchanges of equal components preserve the triple system. No symmetry of the original family is assumed.

Fix $X$ to one for the empty set, the top, all unions of the given triples and the required exterior traces from §1. Fix every other set of size at most three to zero. Use the global inequalities of §1 and the host bounds of [recursive deletion, §3](../../../finite203/companions/Frankl-deletion.md). For a host $A$ of size $k>b\ge3$,
$$
 \sum_{Y\subset A,\ |Y|=b} X_Y
 \le c(b,k-1)+(c(b,k)-c(b,k-1))X_A.
$$
If the host is absent the union of its contained members misses a point, giving the smaller bound. The function `cap` evaluates the cited initial caps and the recurrence by averaging over deleted points.

For a component on $B$ and a fixed exterior $E\subseteq V\setminus B$, its fibre consists of all $s\subseteq B$ with $E\cup s$ present. A nonempty fibre contains $B$, is union-closed and is stable under joining each prescribed triple on $B$. Starting at the full trace and deciding the other masks in decreasing order enumerates these fibres exactly. When a trace is added, every required strict union is larger and has already been decided. This checks all pairs at the time their second trace is added.

| Component | Occupied labelled fibres | Distinct vectors of orbit counts |
|---|---:|---:|
| $P_1$ | 90 | 24 |
| $D_2$ | 2,216 | 450 |
| $P_2$ | 808,154 | 15,913 |

For each signed integer vector $w$ in the certificate, constant on orbits within $B$, bound $\sum_s w_s X_{E\cup s}$ by the maximum of zero and the scores of occupied fibres consistent with the fixed entries. The zero option allows an empty fibre even when it could be ruled out. The inequality holds before averaging. Sum these inequalities and nonnegative integer multiples of the global inequalities. Substitute the fixed entries and minimize each remaining coefficient $c$ over $[0,1]$ by using $\min(0,c)$. A positive excess over the summed right hand sides proves impossibility.

| Triple layer | Global terms | Fibre terms | Integer excess |
|---|---:|---:|---:|
| $D_2+3P_1$ | 9 | 206 | 193,519,402 |
| $P_2+3P_1$ | 12 | 160 | 829,792,296 |
| $2D_2$ | 15 | 66 | 744,781,222 |
| $2P_2$ | 19 | 70 | 2,112,613,076 |
| $D_2+P_2$ | 25 | 138 | 730,638,809 |

The first two rows exclude the remaining ways to have five triples. The last three rule out the coexistence of two pair components. In particular $N_3\le4$ before the next calculation.

## 3. Feeding the cap back into recursive deletion

Use [the path calculation, §5](../paths/README.md) with four replacing five. As in [the extension and partner calculation, §§5–6](../extension-partners/README.md), retain the two aggregate inequalities, selected rows, and eight root Gram matrices. The programs `upper/check.py` and `upper/reuse.py` rebuild the aggregates. The inequality $N_3\le4$ may be multiplied by a membership indicator or an indicator for a triple with a specified extension count before averaging. These are the rows in `anchors` and `tags`. The previous ceiling 1,519 permits use of the interval 1,491–1,535 whenever $m\ge1491$. The upper certificate has 20,753 rows and gives $m<1513$, hence $m\le1511$ by oddness. Smaller sizes already satisfy this.

For $N_4$, use the interval 401–1,511 and the recursive inequalities and Gram matrices of the [normalized upper bound](../../../finite203/companions/Frankl-normalized-upper.md), [marked deletion](../marked-deletion/README.md) and [marked intervals](../marked-intervals/README.md). The exact list of generators is in `upper/fours.py`. Append $455 X_3\le4$, where $X_j$ now denotes mean membership over all $j$-sets. This second calculation uses 287,878 rows and 7,850 Gram matrices. It allows triples.

In both calculations sum nonnegative integer multiples of inequalities with right side zero and subtract integer quadratic forms $d^T G d$ for positive semidefinite $G$. The resulting expression $q$ is nonpositive. For objective $L$ and positive integer scale $u$, write $q-u^2L=c_0+\sum c_i y_i$. All remaining variables lie in $[0,1]$, so $u^2L\le-c_0-\sum_i\min(0,c_i)$. For $L=1365X_4=N_4$ the resulting upper bound is
$$
 \frac{27737220575213095774069766059}{400000000000000000000000000}<70.
$$

## 4. Lifting to pairs of memberships

It remains to exclude $D_2+2P_1$ and $P_2+2P_1$ to prove the table in the claim. In each case let $Q(A,S)=E[x_Ax_S]$ for a four-set $A$ and another set $S$. The joint orbit keeps the pair of masks on the pair component up to its automorphisms. On each isolated triple and the unused block record the two counts and their intersection count. These give the four Venn region sizes. Sort the isolated triples and identify simultaneous exchange of the two arguments. The checker generates all permutations of the pair support to verify its canonical representatives.

Use the size interval, the degree, coatom and exterior constraints, and $x_S\le x_{S\cup T}$ for every prescribed triple $T$. Also use local weighted inequalities whose score is nonpositive on every occupied fibre and zero on the empty fibre. The checker enumerates the labelled fibres again to test each score. There are five such tests for an isolated triple, 26 for $D_2$ and 21 for $P_2$.

For each selected anchor multiply these inequalities by $x_A$ and separately by $1-x_A$ before averaging. Retain unconditional inequalities too. Use $\max(0,X_A+X_S-1)\le Q(A,S)\le\min(X_A,X_S)$. Both factors present force the union, so one may bound $Q(A,S)$ by $Q(A,A\cup S)$ or $Q(A\cup S,S)$ when those terms are retained. Any omitted inequalities only weaken the system.

The program `lift/verify.py` rebuilds the rows in `lift/model.py`, removes duplicates, and sums the indicated nonnegative integer multiples. Here all right hand sides are zero. After fixed substitutions the minimum of the summed expression over the unit box is strictly positive in both cases.

| Pair with two isolated triples | Interval | Four-set anchors | Nonzero multipliers | Integer excess |
|---|---|---:|---:|---:|
| $D_2$ | 551–1,511 | 36 | 1,068,239 | 9,999,999,994,609,673 |
| $P_2$ | 467–1,511 | 40 | 1,301,460 | 9,999,999,936,805,328 |

These seven exclusions leave the nine patterns stated above. There are 556 odd sizes in the outer interval. The argument does not exclude all fifteen-point families.

## 5. Verification

From this directory, with Python 3.10 or later and assertions enabled, run the following in Bash.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
~~~

The optional command `python3 -IB replay.py 5` runs the five checks in parallel and uses more memory. The [reference output](replay.txt) gives all exact fractions and margins. No optimizer is needed. HiGHS, MOSEK and Gurobi were used for discovery. Earlier results cited above, including the normalization, classification, local caps and the separate 401-member proof, are mathematical inputs. This AI-assisted draft and the translation to the integer checks require independent review.

# Largest members and adjacent ranks on fifteen points

Research draft for independent review, 23 December 2026.

**Conditional result.** Assume the [previous calculation](../harmonic/README.md) and its prerequisites for a normalized minimum **among counterexamples on at most fifteen points**. Its size is odd and at most 1,057. On the interval $961\le m\le1057$ the new [integer replay](replay.txt) gives $m<1047$. Consequently the ceiling becomes **1,045**. With the [579-set draft](../six/README.md) this leaves 234 odd sizes. No ceiling on arbitrary counterexamples follows.

The model retains the [six triple types](../predecessors/README.md). It adds 5,642 probabilities describing the largest member of a host. All six types are treated together. The calculation also relates counts at adjacent ranks using the normalized order of the columns.

## Union within each type

Use joint probabilities throughout. Let $p$ be the probability of a type, $x_A$ the probability of that type and membership of $A$ in canonical coordinates, randomized by block symmetries. For two specified positions $A,B$, closure implies
$$
 x_A+x_B\le p+x_{A\cup B}.
$$
For a block of size $d$ with occupancies $a,b$, all union sizes from $\max(a,b)$ through $\min(d,a+b)$ can occur. [The generator](layer.py) takes a subset of these inequalities and removes duplicates. For example, in the three-disjoint-triple type, a row with two points of each triple and no exterior points, together with the full exterior, forces the corresponding twelve-set.

Fix any anchor and choose a union of some of the prescribed triples. Let $R$ be its $r$ points outside the anchor, and $n_j$ the number of present extensions by exactly $j$ points of $R$. If any such extension is present, the extension by all of $R$ is present. The [earlier extension bound](../harmonic/README.md#extensions-within-blocks) can therefore be applied with the constant multiplied by $n_r$. For $2\le j\le r$ we also have
$$
 (r-j+1)n_{j-1}\le (j-1)n_j+\binom rj n_r .
$$
Indeed a missing $j$-extension contains at most one present $(j-1)$-extension. This argument works even for an absent anchor.

## Matching the largest member to recursive deletion

Write $J(T)$ for the union of the members inside $T$, itself present since the empty set belongs to the family. For $S\subseteq T$ let $M(S,T)$ be the probability of the given type and $J(T)=S$. These are [coordinates 381](maximum.py) except that $M(T,T)=x_T$. The key sorts **paired** block occupancies together. Forced zero cases include a proposed maximum omitting part of any triple in $T$.

Sum over $S$ to recover $p$. For $S\subseteq V\subseteq T$ one has $M(S,T)\le M(S,V)$. If $S\ne T$, then $M(S,T)+x_T\le p$. For $V=T-\{i\}$,
$$
 J(V)\subseteq J(T)\cap V .
$$
Hence each upper tail of the size, and of the size inside any one block, on the left is bounded by the corresponding tail on the right. To count the right side at the threshold, include the cases where $J(T)$ has exactly the threshold count and omits $i$ in the counted region. Higher counts always qualify. If the block does not contain $i$, the threshold count always qualifies too.

A fixed present $A\subseteq T$ must lie in $J(T)$. For each rank $a$ the number of members of that rank within $T$ is at most the inherited cap $c(a,|J(T)|)$, interpreted as zero for a smaller maximum. These tests are applied for selected sizes. The multiplicity of a fixed block vector inside another is the product of the binomial coefficients in the blocks.

Finally sum over types and pairs $S\subseteq T$ of sizes $a<r$. The result is
$$
 \binom{15}r\binom ra Z(a,r-a),
$$
where [Z](../middle/probe.py) is the probability that a specified $a$-subset is the maximum in a uniform $r$-set. To see the deletion formula, delete $15-r$ points in random order. At a stage with $k+1$ points and current maximum of size $b$, there are $k+1-b$ choices outside the maximum, leaving it unchanged. The other $b$ choices perform one uniform principal-ideal deletion. The factors for these two transitions are precisely the recurrence for `weight`, whose path probabilities already include the uniform choices inside the maximum. Divide by the number of ordered deletions and by $\binom ra$ for the position of the maximum. Empty maxima need no coordinate in the path sum for $a\ge3$. The [example checks](examples.py) independently compute all maxima by subset unions and path probabilities by explicit deletion.

## Consecutive ranks for a center and a leaf

Use the inherited star normalization. Choose one leaf $y$ of each center $x$. Every row containing $y$ contains $x$, and every row with $x$ but without $y$ can add $y$. The latter rows are called splits for this pair. Write $d,t$ for the counts of present immediate extensions and predecessors. Count row and pair incidences at rank $a$ by

* $U_a$ for rows missing $x$ that can add $x$,
* $S_a$ for splits,
* $V_a$ for rows from which $y$ can be removed.

These correspond respectively to indices 312, 315 and 314 after multiplying by $3\binom{15}a$. [The inequalities](transport.py) follow from the next observations.

1. Adding $x$ to a row counted by $U_a$ produces a split with at least one predecessor. Every other addition survives by closure, and $y$ becomes addable, so $d$ does not decrease. For a fixed pair the image determines the original row. Each other addition at the original row gives a row counted by $U_{a+1}$, with at most its predecessor count as multiplicity.
2. Adding $y$ to a split gives a bijection to $V_{a+1}$. At most one addition is lost. Every removal other than $x$ survives by stability, and $y$ becomes removable. Thus the predecessor count cannot decrease.
3. Every predecessor of a split either removes $x$, giving a row counted by $U$, or is itself a split. With sums counting multiplicities this gives the identity
$$
 \sum_{S_{a+1}}t=|U_a|+\sum_{S_a}(d-1).
$$
On any subset of splits at the upper rank, $\sum(t-1)$ is bounded by the second term. Adding any $j$ of the $d-1$ directions other than $y$ gives an upper split of multiplicity at most $\binom{a+j-1}j$ because $x$ remains.
4. For a pair with $z$ splits, each split has
$$
 z\ge L(a,d,t)=\max\left(5,\left\lceil\frac{962}{2^a}\right\rceil,2^{d-1}+\max(0,t-1)\right).
$$
Five center edges are inherited. Joining a fixed split to at least $(m+1)/2$ rows missing $x$ produces splits, with at most $2^{a-1}$ inputs per output. The last term counts the cube of upper splits and its bottom row's split predecessors. Thus summing $5/L$ over the splits of each pair gives at least five. There are $15-N_{14}$ centers since exactly their coatoms are absent. This proves the last weighted inequality, and the total count of $U$ is at least five per center as well.

## Reproduction

The replay uses 601,427 linear rows and 7,874 Gram blocks with the [integer objective argument](../planes/README.md#exact-bound) at scale $10^{40}$. It checks the earlier source versions and reconstructs the directions and the new inequalities. Discovery used Gurobi on six threads. All comparisons in the proof replay use integers. The additional tests use six explicit examples for the orbit identities and three stable examples with one to three centers for the transport counts, with a test lower endpoint of 301. These examples check formulas only. The structural assumptions and earlier exclusions require separate review.

Run here with Python 3.10 or newer and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB examples.py | diff -u tests.txt -
```

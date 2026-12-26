# Four and five disjoint triples in a proposed Frankl counterexample

Research draft for independent review, 13 December 2026

**Proposed result.** Suppose a strict counterexample exists on at most fifteen points. Minimize its number of members in that class and apply the stable normalization of the [center argument](../../../finite203/companions/Frankl-centers.md). In the resulting family the following hold.

1. Five pairwise disjoint triples are impossible.
2. If the triple layer consists of exactly four disjoint triples, the family has at least **467 members**.

Together with the [intersecting-triples argument](../intersecting-triples/README.md), this leaves **four possible triple patterns below 467 sets**. There can be zero, one, two or three triples, all pairwise disjoint. These patterns can have many completions. At all sizes, five triples would now require one intersecting pair and three isolated triples.

The main calculation uses two linear certificates and only single-triple local inequalities. It does not use the separate 567-member estimate in Section 5, the 361-member bound, or the new complement theorem. The latter theorem enters through the intersecting-triples argument when combining conclusions.

## 1. Hypotheses and a cube for a single triple

The [previous reductions](../paths/README.md) give a union-closed family $\mathcal F$ on fifteen points with the empty set and top, odd size $m\le1519$, at least twelve 14-sets, no singleton or pair, and at most five triples. Every point has degree at most $(m-1)/2$. In the five-disjoint case these hypotheses prescribe exactly the triple layer. In the four-disjoint case we assume this is the exact layer and test $m\le465$.

For a triple $T\in\mathcal F$, consider the fibres
$$
 H_I=\{s\subseteq T:I\cup s\in\mathcal F\},\qquad I\cap T=\varnothing.
$$
Each occupied fibre contains $T$ and is union-closed. For distinct $i,j,k$ in $T$,
$$
 |H_I|-d_j(H_I)-d_k(H_I)\le 1_{\{i\}\in H_I}.
$$
The left side counts traces avoiding both $j,k$ minus traces containing both. The empty trace can be paid for by the full trace. In fact the right side may be multiplied by $1_{\varnothing\in H_I}$, since an impure fibre has at most one trace avoiding both. The sum of the left sides is positive by strict failure, so some pure fibre contains $\{i\}$. This holds for each $i$.

Let $U_T$ be the union of all members disjoint from $T$. It is a member, and adjoining it to those singleton witnesses and taking unions gives
$$
 U_T\cup s\in\mathcal F\quad(s\subseteq T).
$$
This lemma holds independently of ground size. With five disjoint triples covering the ground, $U_T$ is the complement of $T$. With four disjoint triples, $U_T$ includes the other three triples and some subset of the three unused points. Thus for each trace $s$ the sum of the eight membership indicators with exterior containing all the other triples and arbitrary unused points is at least one.

Two more local inequalities use the counts $n_b$ of size-$b$ traces. They are $n_1\le n_2+n_3$ and $2n_1\le n_2+3n_3$. Both follow from $n_2\ge\binom{n_1}{2}$ and occupancy forcing the top. The checker also verifies these and the three original singleton tests directly on all 90 occupied fibres. Empty fibres cause no contribution.

## 2. Keeping two rows together

Partition the ground into five blocks of three points. The first $k=4$ or $5$ blocks are the prescribed triples. If $k=4$ the last block is just the unused points. Relabel uniformly within each block and permute the prescribed triples uniformly. An individual family need not be invariant.

Write $X(B)$ for the expected membership indicator and $Q(A,B)$ for the expected product of the two indicators. A single set is indexed by its block sizes, sorting just the first $k$. For a pair the data for block $T$ are
$$
 (|A\cap T|,\ |B\cap T|,\ |A\cap B\cap T|).
$$
Again sort just the first $k$ records and choose the lesser encoding under exchange of the two members. These identifications are exact, since the three counts determine the four Venn-region sizes in each block. The product at equal sets is a single indicator. Known indicators are substituted immediately. Force all unions of prescribed triples, the top and the five-block cubes above when $k=5$. Forbid the other nonempty sets of rank at most three.

Choose an anchor mask $A$ from the list printed in the replay. Bits $0,1,2$ encode the first block, and similarly for successive blocks. The anchor is an arbitrary subset, with no assumption that it occurs. For each ordinary linear inequality the two lifts count its terms on the events that $A$ occurs and that it is absent. They replace $1,X(B)$ respectively by
$$
 X(A), Q(A,B)\qquad\text{and}\qquad
 1-X(A), X(B)-Q(A,B).
$$
The benefit is that the **same pair** is counted for both choices of first row, and closure sends that pair to another represented pair. The following rules suffice to reconstruct model.py.

* Lift $m\le H$, where $H=1519$ or $465$, and $1+2\deg(j)-m\le0$ for each point. In the four-block case lift the lower bound of twelve on 14-sets and use the eight unlifted cube inequalities of Section 1 for the first triple.
* Use $Q(A,B)\le X(A),X(B)$ and $Q(A,B)\ge X(A)+X(B)-1$. Use $Q(A,B)\le Q(A,A\cup B)$ and, where included, $Q(A,B)\le Q(A\cup B,B)$. The second comparison is used when the union differs from both factors, neither the partner nor union is fixed, and at least one has a shape from the anchor list.
* For each prescribed triple $T$ lift $X(B)\le X(B\cup T)$. For a fixed exterior on any one prescribed triple lift the five local inequalities of Section 1. The loops retain representatives of the ordered pair types for the first comparisons and representative exteriors for the local tests. Every row holds before averaging. Omitting repeated or unused tests can only weaken the system.

All rows have sign $\le0$ and all variables lie in $[0,1]$. The checker multiplies rows by nonnegative integers and adds them. In the result the constant plus all negative nonconstant coefficients gives a lower bound for the left side.

| Exact layer | Size ceiling tested | Variables apart from the constant | Rows used | Positive integer lower bound |
|---|---:|---:|---:|---:|
| Five disjoint triples | 1,519 | 4,831 | 78,479 | 99,999,999,996,866,794 |
| Four disjoint triples | 465 | 20,697 | 300,127 | 99,999,999,998,963,263 |

Both lower bounds are strictly positive, a contradiction. This eliminates the five-disjoint layer on the whole remaining interval. In the four-disjoint case oddness gives the next possibility 467.

## 3. Consequences for the size and ground questions

The [path classification](../paths/README.md) left 17 triple patterns. The first certificate removes one at every size. Below 467 the intersecting-triples argument removes eleven more, and the second certificate removes the four-disjoint pattern. The remaining four cases include the case of no triples. There the [minimum-five exclusion](../../../finite203/companions/Frankl-minimum-five.md) and [center exclusions](../../../finite203/companions/Frankl-four-certificates.md) require a four-set. The four-pattern conclusion is for a normalized minimum on at most fifteen points. It does not apply to every family on a larger ground.

## 4. Reproduction

From this directory, use Python 3.10 or later with assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
{ python3 -IB check.py && python3 -IB audit.py; } | diff -u replay.txt -
~~~

The [log](replay.txt) includes a diagnostic on six explicit closures with frequent points. The audit counts pairs directly and checks local inequalities only. For a record $(a,b,h)$ the ordered-pair multiplicity inside its block is $\binom3a\binom ah\binom{3-a}{b-h}$. Multiply the five multiplicities and the number of distinct permutations of the first $k$ records. When exchanging the members changes the ordered type, count only the chosen order. These computations supplement the proof. Gurobi was used to find the linear combinations. No optimizer is required for replay.

## 5. An independent size inequality without the earlier upper bound

For a strict counterexample on fifteen points containing the empty set and having exactly five triples forming a partition, an independent calculation gives **at least 567 members**. This argument needs neither stable normalization nor the earlier upper bound. A singleton would force a frequent point by injection. For a pair, adjoining it injects the members avoiding both into those containing both, making the sum of their degrees at least $m$. Thus the forbidden small ranks still apply. The cube argument in Section 1 supplies the same fixed entries.

Write $s$ for a sorted five-tuple of block sizes, $M_s$ for its multiplicity, and $x_s$ for the mean membership. Start with $15\cdot10^9\sum M_sx_s$ and add nonpositive expressions. The degree contribution with weight $D$ is
$$
 D\left(15+\sum_s M_s(2\sum_i s_i-15)x_s\right).
$$
The other contributions are 15 times upper inequalities after subtracting their right sides.

For one or two chosen triples, fix the exterior with sizes indicated by the three- or four-digit key in the [standalone verifier](Frankl-five-disjoint.py). Price the traces by their individual sizes for one triple, or by index $b(b+1)/2+a$ for two triples with ordered sizes $a\le b$. The expected total is obtained by summing the price times the membership variable over all trace masks. Bound it by the maximum over all union-closed trace families stable under adjoining the chosen triples and respecting the fixed and forbidden entries.

The maximum can be checked by branching only on undecided positive-price traces. Any admissible family contains the closure of its fixed and positive-price traces. Dropping the other traces outside that closure cannot reduce the objective. To include a trace $x$, add its unions with the already included traces and with each union of the prescribed triples. This maintains closure and stability. Prune a branch if adding all undecided positive prices cannot improve the maximum. The first complete orbit of positive masks may be chosen maximal in binary encoding under the local permutations, since these preserve every price and restriction. This gives 212,815 recursion nodes across the 31 tests. A separate run without this symmetry gave identical maxima.

Finally fix one full triple $T$. Inside each other block record the number $i$ of singletons and $j$ of pairs which occur when added to $T$ alone. They satisfy $\binom i2\le j\le3$. Any combination of the choices on the four blocks coexists over $T$ by taking unions. The per-block counts are $(1,i,j,1)$. The extension price is positive only for patterns with a single full triple and at least three empty blocks. All such rows through $T$ are accounted for exactly by this construction. Other rows outside the constructed product contribute at most zero. The program maximizes the product price over the 1,365 multisets of four possible block records, obtaining 101,212,406,014. Averaging over the distinguished triple gives coefficient $M_s x_s$ times the number of full blocks divided by five for each price.

After the additions, substitute fixed entries and minimize each remaining term separately on $[0,1]$. The [integer replay](Frankl-five-disjoint-replay.txt) gives
$$
 15\,000\,000\,000\,m\ge 8\,490\,817\,660\,170>566\cdot15\,000\,000\,000.
$$
Run this check separately with Python 3.10 or later using python3 -IB Frankl-five-disjoint.py. It uses only the standard library. This additional method is available for comparison with the two main certificates.

All results are AI-assisted drafts for independent review. The arithmetic checks do not replace review of the reductions and their translation. The unrestricted 401-member and sixteen-element goals remain open.

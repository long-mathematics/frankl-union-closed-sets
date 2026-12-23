# A local allocation test exact for triple systems

[Original criterion](../../../generators/two-laws/core.md) · [Earlier dual](../prices/) · [Triple classification](../../triple-systems/) · [Integer data](masses.json) · [Replay](checked.txt) · [Research log](../../ongoing.md)

**Research draft for independent review, 23 December 2026.** Restrict the local inequalities to sets compatible with the prescribed rows. For arbitrary set sizes this gives a sufficient test for Frankl-completeness (FC). For a family of triples it is necessary and sufficient. It certifies the two configurations M3 and M4 excluded by the [earlier method](../prices/checked.txt).

The proof works on each exterior fibre separately. A strict inequality for fibres missing the empty trace supplies a second proof of the finite input needed for the [uniform threshold estimate](../../fc-tail/), with larger constants. Neither result settles Frankl's conjecture.

## 1. The test

Let $G$ be a finite nonempty collection of sets of size at least two, on $V=\bigcup G$. Assign numbers $a_{ve}\ge0$ to $v\in e\in G$ and set
$$
 w_v=\sum_{e\ni v}a_{ve},\qquad w(A)=\sum_{v\in A}w_v,\qquad W=w(V)>0.
$$
For $v\in V$ call $S\subseteq V\setminus\{v\}$ allowed if **no** $e\in G$ through $v$ has $e\setminus\{v\}\subsetneq S$. Equality is allowed. Impose only
$$
 \boxed{\qquad\sum_{e\ni v}(2^{|e\cap S|}-1)a_{ve}\le w(S)
                   \qquad(v\in V,\ S\text{ allowed}).\qquad}       \tag{1}
$$
The [old budgets](../../../generators/two-laws/core.md) imply this even on forbidden sets by summing over the intersections with $S$. The difference is that a receipt requiring $v$ to force every member of $S$ cannot coexist with a prescribed row through $v$ that lies strictly inside $\{v\}\cup S$.

**Theorem.** Let $B\subseteq 2^V$ be union-closed and stable under adjoining any member of $G$. For all nonnegative masses $\mu$ on $B$ increasing under inclusion, (1) implies
$$
 s_\mu(B):=\sum_{Y\in B}\mu(Y)(2w(Y)-W)\ \ge\ 0.                   \tag{2}
$$
If $\varnothing\notin B$, the right side can be replaced by
$\sum_{Y\in\min B}\mu(Y)w(Y)$, with all inclusion-minimal rows counted. For a union-closed extension of $G$ on a larger ground apply this to each exact trace outside $V$ and sum. Thus some point of positive weight occurs with probability at least half for any increasing probability law. In particular $G$ is FC.

## 2. Proof

Pair rows differing only at $v$. Each such pair contributes a nonnegative amount to the $v$ part of (2). An unpaired omission of $v$ at $X$ sends $\mu(X)a_{ve}$ for each $e\ni v$ to a chosen inclusion-minimal $Y\in B$ with
$$
                      X\cup\{v\}\subseteq Y\subseteq X\cup e .
$$
This is possible by stability. Put $D=Y\setminus X$. Then $v\in D\subseteq e$ and $|D|\ge2$. For every arrival we can replace $\mu(X)$ by $\mu(Y)$ for an upper bound.

Fix $Y$. Use the preorder $i\preceq j$ on $Y$ meaning that every row of **$B\cup G$** contained in $Y$ and containing $i$ contains $j$. It is essential to include $G$ even on a fibre where its rows are absent. Union of $X\in B$ with any such row remains in $B$. Identify equivalent points to obtain a finite poset of classes.

For an arrival, $D$ is downward closed since $X\in B$. Also $v\preceq j$ for every $j\in D$, as otherwise adjoining a witnessing row to $X$ contradicts minimality of $Y$. The class $L$ of $v$ is therefore minimal in the entire poset. Let $R=R_L$ be the set of points whose only minimal class below them is $L$. Then
$$
                       L\subseteq D\subseteq R\cap e .
$$
The $R_L$ are disjoint. For every $v\in L$ the set $R\setminus\{v\}$ is allowed in (1). Indeed $v$ forces every point of $R$ in any prescribed row through $v$ contained in $Y$. Every $j\in R$ with some $i\in L$ distinct from $j$ is an unpaired occurrence, since $Y\setminus\{j\}$ would contradict $i\preceq j$.

Count incoming mass in units of $\mu(Y)$, equivalently bound the sum of the assigned coefficients before multiplying by that common upper bound. For fixed $v,e,D$ there is at most one source $X=Y\setminus D$.

* If $L=\{v\}$, there are at most $2^{|(R\setminus\{v\})\cap e|}-1$ choices of $D$ for each $e$. By (1) the total cost is at most $w(R\setminus\{v\})$, all available.
* If $b=|L|\ge2$, take a cyclic permutation $\pi$ of $L$. For each $v\in L$ only $e\supseteq L$ contribute, with at most $2^{|R\cap e|-b}$ choices. By (1) on $R\setminus\{v\}$ and on $\{\pi(v)\}$,
$$
 2^{b-1}\sum_{e\supseteq L}2^{|R\cap e|-b}a_{ve}
 \le w(R\setminus\{v\})+w_{\pi(v)} .
$$
Indeed each contributing coefficient on the left is the sum of $2^{|R\cap e|-1}-1$ and one. Summing over $v$ gives a total cost at most $b\,w(R)/2^{b-1}\le w(R)$, again all available.

This pays every omission. When the empty row is absent every minimal row has only unpaired occurrences and receives no charge, proving the additional term.

## 3. Further consequences

**Minimal rows.** For any minimal nonempty $Y\in B$ with $k=|Y|\ge3$, the following amount can be retained on the right of (2), summed over all such $Y$ and taking $\mu(\varnothing)=0$ if absent:
$$
 w(Y)\left(\mu(Y)-\frac{k-1}{2^{k-1}-1}\mu(\varnothing)\right).       \tag{3}
$$
Only the empty source is possible. If it is present then $G\subseteq B$ by stability. Thus $Y\setminus\{v\}$ is allowed for every $v\in Y$. Every contributing $e$ contains $Y$. Applying (1) for each $v$ bounds its incoming coefficient sum by $w(Y\setminus\{v\})/(2^{k-1}-1)$. All occurrences are unpaired. This extends the [strict term](../prices/) to the new test.

**Feedback.** Fix nonnegative weights $w$. Let $T_v(w)$ be the maximum total incidence mass at $v$ subject to (1) with these right sides. The singleton constraints bound every variable. This map is monotone, homogeneous and positive on positive vectors. As in the [ratio argument](../feedback/), feasibility is equivalent to $w\le T(w)$ for some nonzero $w\ge0$, by scaling each local solution down to total $w_v$. The dual alternative for infeasibility is a collection of nonnegative numbers $q_{vS}$ on allowed pairs such that, for every $v\in e\in G$,
$$
 \sum_{S\text{ allowed at }v}q_{vS}(2^{|e\cap S|}-1)
     >\sum_{i,S:\ v\in S}q_{iS}.                                    \tag{4}
$$
Indeed the columns of (1) after moving $w(S)$ to the left have a convex combination in the nonpositive orthant exactly when (1) is feasible with $W=1$. Otherwise strict separation from that orthant gives (4).

A strict counterexample must admit (4) simultaneously for all its nonempty rows. It cannot contain a singleton or pair. The same alternative holds for the [minimum weighted obstruction](../../triple-equality/) there, which has no singleton or pair either. To see this, if (1) holds, some $a_{ve}>0$ and all points of $e$ have positive weight by the singleton inequalities. A minimal nonempty row inside $e$ now gives strictness by (3).

## 4. Triples

For triples set $\ell_{vi}=\sum_{e\supseteq\{v,i\}}a_{ve}$ for $i\ne v$. Condition (1) reduces exactly to
$$
 \ell_{vi}\le w_i,\qquad
 \ell_{vi}+\ell_{vj}+a_{v,\{v,i,j\}}\le w_i+w_j
                   \quad(\{v,i,j\}\in G).                          \tag{5}
$$
An allowed set contains no pair completing a triple with $v$, or is itself such a pair. In the former case its inequality is the sum of the singleton inequalities. In the latter case one extra copy of the mass on that triple is required. With $W=1$ this is a linear program with $3|G|$ incidence variables and at most $|V|(|V|-1)+3|G|$ load constraints.

**Characterization.** A triple system is FC if and only if (5) is feasible. Sufficiency is Section 2. For necessity use the [triple classification](../../triple-systems/). Every FC triple system contains one of the seventeen systems in Table 2. The [integer assignments](masses.json) satisfy (5) with positive point weights on each of the seventeen. Extend by zero to all further incidences. A new triple through $v$ with zero mass satisfies the second bound by the first two singleton bounds. For example, in point order within each displayed triple,
$$
\begin{array}{c|ccc|c}
 &123&134&\text{third triple}& w\\ \hline
 \mathrm{M3}&(2,3,2)&(1,2,2)&145:(2,2,3)&(5,3,4,4,3)\\
 \mathrm{M4}&(4,7,4)&(4,5,7)&156:(4,6,6)&(12,7,9,7,6,6)
\end{array}
$$

The only classification inputs required are the extension enumeration and non-completeness of the seven path types. These give a separate proof with the new positive witnesses. Grow each connected component one meeting triple at a time. The 471 extensions checked in the paper either give another listed path or contain one of the seventeen systems. Disjoint unions of listed paths are non-FC by products of the negative witnesses containing the empty row. In particular every system avoiding the seventeen has at most half as many triples as support points, by adding the corresponding path inequalities.

## 5. The uniform threshold with smaller certificates

Whenever (1) holds with **positive point weights**, the pattern satisfies the [common-extension margin](../../fc-tail/#1-common-extensions) after rescaling. In that notation use counting mass. If $R\setminus B$ is nonempty, $B$ cannot contain the empty row, since union with it would put every extra in $B$. The pattern is nonempty, so $B$ cannot be empty either. Section 2 now gives $s(B)\ge\min_v w_v$. Scale all weights by $2^{|V|}/\min_v w_v$ to dominate $|R\setminus B|$. With no extras (2) suffices.

Consequently in [the uniform-family proof](../../fc-tail/#6-application-to-uniform-families) one can use the ordered-triple lemma and then count **all seventeen** connected patterns by their common tails. Each has $O_k(n)$ copies in the bounded-degree triple system and $O_k(n^{k-4})$ tails per copy. The deletions cost $O_k(n^{k-3})$. The path count at the end of Section 4 and the same lower construction finish the proof. This route uses neither the special boundary inequalities nor the six small-margin certificates. Those certificates still give substantially better explicit constants, including the 30-edge matching bound.

## 6. Verification

Run with Python 3.10 or later and assertions enabled from this directory.

~~~sh
python3 -IB check.py | diff -u checked.txt -
(cd ../prices && python3 -IB check.py | diff -u checked.txt -)
~~~

The [checker](check.py) uses the triple order in the [classification verifier](../../triple-systems/anc/verify.py) and increasing point order within each triple. It checks all 195 incidence entries by integer arithmetic, verifies (5) and independently enumerates every allowed subset for (1). It reuses only the negative and structural parts of the earlier classification check. The second command checks the earlier strict alternatives for M3 and M4. The integers were found by mixed integer optimization with SciPy and HiGHS. Replay needs only the standard library. The general proof and its applications await independent review.

# A size bound from the fibres of one triple

Let a separating union-closed family on $q$ points contain the empty set and have every frequency strictly below half of its $m$ members. If $S$ is a triple, let $d$ count its disjoint **nonempty** members, $e=q-3$, and $r$ be the number of distinct nonzero incidence columns in the subfamily disjoint from $S$. Put $\eta=1$ for odd $m$ and $\eta=2$ for even $m$. Then

$$
m\le 8d+2-9\eta-2(e-r).
$$

Thus on fifteen points, a triple with exactly 32 disjoint nonempty members forces **$m\le241$ for odd $m$ and $m\le232$ for even $m$**. Together with the 32-member lower bound this forces at least **33** disjoint nonempty members whenever $m\ge243$ is odd or $m\ge234$ is even. These statements count $m$ after adjoining the empty set. [Lower bound of 32](../avoidance/)

## Proof in arbitrary dimension

For a base $K\subseteq U\setminus S$, its fibre is $L_K=\{A\subseteq S:K\cup A\in\mathcal F\}$. Every occupied fibre is union-closed and contains $S$, by union with the fixed member $S$. A fibre is pure if it contains the empty trace, so there are $d+1$ pure bases. Let $t$ count occupied impure bases. For an occupied fibre $L$ define

$$
W(L)=\sum_{A\in L}(2|A|-3),\qquad
D(L)=8\mathbf1_{\varnothing\in L}+3W(L)-|L|.
$$

The 45 pure trace families have $D(L)\ge0$. The 45 impure ones have $D(L)\ge2$. These finite inequalities can be checked by listing the $2^7$ possible trace families containing $S$ and discarding those that fail union closure. Four types in each class attain the respective minimum. At the empty base the fibre is exactly $\{\varnothing,S\}$: a strict counterexample has no one- or two-element member. Its contribution $D=6$ improves the total slack. Therefore

$$
6+2t\ \le\sum_{K:L_K\ne\varnothing}D(L_K)
=8(d+1)-m+3\sum_{i\in S}(2\deg(i)-m)
\ \le\ 8(d+1)-m-9\eta .
$$

It remains to justify $t\ge e-r$. The family of occupied exterior bases is union-closed, separates the $e$ exterior columns and contains their full set $Y$. For each exterior point $i$ let $Q_i$ be the union of the bases omitting it. Then $Q_i$ is occupied and $i\notin K$ is equivalent to $K\subseteq Q_i$ on occupied bases. Consequently the $Q_i$ are distinct and proper. If $Q_i$ is pure, it is also the largest pure base omitting $i$. Thus at most one such $Q_i$ can be pure in each of the $r$ nonzero pure-column classes and at most one in the possible zero-column class. When a zero column exists, $Y$ itself is impure and distinct from every $Q_i$, supplying the extra impure base. This proves the stated bound. The use of maximal omission bases follows the upstream construction. [Asaka-Astronage’s avoidance proof, in the fourteen-point archive](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/frankl-14-publication.zip)

## The case of 32 disjoint members

Here the disjoint subfamily $H$ has 33 rows including the empty set. Four-point avoidance implies $\Delta(H)\le32-14=18$. The twelve-point theorem gives $\Delta(H)\ge17$. If it equals 17, Peng’s Proposition 6.2(a) gives $r\le7$. At degree 18, his top-fibre lemma (Lemma 6.1) preserves rank and maximum degree in a subfamily of 31 rows, since $18+2\le31\le33$. Proposition 6.2(b) gives $r\le8$. Substituting $e=12$, $r\le8$ gives the two bounds above. At degree 17 they sharpen to 239 for odd $m$ and 230 for even $m$. The dimension-free fibre inequality itself uses neither Peng’s classifications nor the fourteen-point theorem. [Peng, Lemma 6.1 and Proposition 6.2](https://doi.org/10.5281/zenodo.24386036) · [Four-point avoidance](../avoidance/)

Run the finite local check using the standard Python library.

    python3 -IB check.py

## The remaining 32-member branches

Of the 71 possible cases for the 33-row family $H$, **59 have independently checked DRAT exclusions**. They exclude all cases with $\Delta(H)=17$ and all cases with $r=6$. A surviving family with $d=32$ must therefore have $\Delta(H)=18$ and $r=7$ or $8$. In particular some exterior point occurs in exactly 18 disjoint members and is absent from exactly 14 nonempty disjoint members. The same exclusions apply on any larger normalized ground where $|\bigcup H|\le12$ and every exterior point has at least 14 nonempty omissions. If every point has at least 15 omissions, then $d=32$ is impossible. For example, this forces $d\ge33$ on seventeen points when $|\bigcup H|\le12$, by the affine avoidance bound at $e=14$.

The classification uses two distinguished points. Choose a maximum-degree point $t$ of degree $a$. Choose $p$ of maximum degree $b$ in the family omitting $t$ and maximal under column inclusion in $H$ among these choices. A proper dominator would have at least this degree on the omission family; it cannot be $t$. Thus $p$ and $t$ are maximal columns. Write $j$ for their joint frequency. Their four layers have sizes $33-a-b$, $b$, $a-j$, $j$, respectively. On deleting $t$ there are $33-a$ rows, so $b\ge\lceil(33-a)/2\rceil$ by the small-family bound. The full set and the $r-2$ maximal omission sets for the other compressed points contain both marks, yielding $r-1\le j\le a-b$. Rank at least six follows from $33>2^5$. All 71 choices result by using $a,r$ in the ranges proved above. [Omission sets and block-size constraints](../avoidance/) · [Peng, Lemma 2.3](https://doi.org/10.5281/zenodo.24386036)

Each CNF uses the avoidance checker’s normalized presence variables and enforces these layer sizes, separation, unions, maximal omission witnesses and the twelve-point budget for the column blocks. A singleton row needs at least three physical points; a pair row needs at least three between its two blocks. Regeneration uses the same Python-SAT, Kissat and DRAT-trim setup as the 31-member exclusion. Run

    python check_32.py --jobs 1

The [manifest](cnf-32.sha256) covers the checked cases, and the driver lists every case outside it. For $r=7$ the remaining $(a,b,j)$ are $(18,9,8)$ and $(18,9,9)$. For $r=8$, all ten cases with $a=18$ remain. Gurobi’s initial six-second-per-case screen reported 37 infeasible and 34 time limits. The counts of proved exclusions above use the independently checked certificates. The unresolved cases permit no conclusion about existence of a fifteen-point counterexample.

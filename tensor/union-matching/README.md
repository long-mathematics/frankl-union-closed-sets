# A determinant for matching unions

[Sharp core frequencies](cores.md) · [Earlier expansion estimate](../../research/full-conjecture/union-products/splits.md#1-an-expansion-estimate-for-arbitrary-set-families) · [Exact checker](check.py) · [Checks](checked.txt) · [Research log](../../research/ongoing.md)

**Research draft, 12 December 2026.** Given a list of sets and the collection of sets containing one of them, a single union with an entry of the list can match the complements of this collection back to the collection itself. One can even prescribe the usage counts of the entries by a simple rule. The matching preserves enough information for a product-measure inequality, coefficient by coefficient. It gives [sharp frequency bounds for a designated core](cores.md), including a worst-case bound on the number of small members through any one low-frequency point.

## 1. One union with prescribed counts

Work on a finite ground $S$. Write $H_e\subseteq S$ for a list of sets, allowing repetitions. Let
$$
 K=\{Y\subseteq S:H_e\subseteq Y\text{ for some }e\},\qquad
 \bar Y=S\setminus Y .
$$
Give the labels distinct commuting variables $t_e$. Index both sides of a square matrix by $K$, in the same order, and set
$$
 M_{A,B}=\sum_{e:\bar B\cup H_e=A} t_e .
$$

**Determinant.**
$$
 \boxed{\displaystyle
 \det M=(-1)^{\sum_{Y\in K}|\bar Y|}
       \prod_{Y\in K}\left(\sum_{e:H_e\subseteq Y}t_e\right).}
 \tag{1}
$$

Indeed left multiplication by the inclusion matrix $Z_{Y,A}=\mathbf1_{A\subseteq Y}$ has determinant one. The result has entries
$$
 (ZM)_{Y,B}=\mathbf1_{\bar B\subseteq Y}\sum_{e:H_e\subseteq Y}t_e ,
$$
since every union in the definition of $M$ belongs to $K$. After removing the displayed row factors the matrix records disjointness of $\bar B$ and $\bar Y$. Their index collection is downward closed. On this collection disjointness factors as
$$
 \mathbf1_{D\cap E=\varnothing}
   = \sum_{R\subseteq D,\ R\subseteq E} (-1)^{|R|}.
$$
The two inclusion matrices have determinant one and the middle diagonal gives the sign in (1). Both factorizations are integral.

**Matching.** Choose any label $e(Y)$ with $H_{e(Y)}\subseteq Y$ for each $Y\in K$. There is a bijection from the complements $\bar B$, $B\in K$, to $K$ sending $\bar B$ to $\bar B\cup H_{j(B)}$ such that the multiset of $j(B)$ is exactly that of the prescribed $e(Y)$.

The monomial with those multiplicities has nonzero coefficient on the right of (1). Hence at least one term of the determinant on the left realizes it. The labels can be rearranged. The statement does not require $j(B)=e(B)$.

## 2. Preserving both the intersection and the union

Given a family $W$ on $S$, write $W\vee H=\{X\cup H_e:X\in W\}$. Without assuming any closure, there is an injection
$$
 W\times K\ \longrightarrow\ (W\vee H)\times 2^S,\qquad
 (X,Y)\longmapsto(X\cup H_j,Y'),
 \tag{2}
$$
preserving $X\cap Y$ and $X\cup Y$ separately.

Fix their values $I$ and $J$. Work first with $W=2^S$. In this class $I\subseteq Y\subseteq J$ and $X=I\cup(J\setminus Y)$. Use the matching on ground $J\setminus I$ for the list $H_e\setminus I$ with $H_e\subseteq J$. Its upward closure consists exactly of $Y\setminus I$ for $Y\in K$ in the interval. Adding $I$ back to the matched output gives $X'=X\cup H_j$. Set $Y'=I\cup(J\setminus X')$. The result is a bijection in this class. Restricting the domain proves (2) for arbitrary $W$.

There is also a probability interpretation of the labels. Let $\mu$ be any product law with $\mu(K)>0$. Start with independent $X\sim\mu$ and $Y\sim\mu(\cdot\mid K)$. Prescribe any selection $e(Y)$ as in §1. The construction with $W=2^S$ gives independent outputs $X'\sim\mu(\cdot\mid K)$ and $Y'\sim\mu$, and the actual union label $j$ has the distribution of $e(Y)$. Indeed the input pairs are equiprobable in each class of positive mass, the bijection interchanges the two laws, and we prescribe the selection counts separately within each class. The label need not be independent of $X$.

## 3. Coefficient inequalities

Write $P_W(z)=\sum_{X\in W}\prod_{i\in X}z_i$. Then
$$
 \boxed{\displaystyle
 P_{W\vee H}(z)\prod_{i\in S}(1+z_i)
   \ \ge_{\rm coeff}\ P_W(z)P_K(z).}
 \tag{3}
$$
Each monomial on the right is preserved by (2). Equivalently, for every $I\subseteq J\subseteq S$,
$$
 |(W\vee H)\cap[I,J]|\ \ge\
 |\{X\in W\cap[I,J]: I\cup(J\setminus X)\in K\}|.                 \tag{4}
$$
This is the coefficient with exponent two on $I$, one on $J\setminus I$ and zero elsewhere.

At all $z_i=1$ one recovers the [cardinality estimate](../../research/full-conjecture/union-products/splits.md#1-an-expansion-estimate-for-arbitrary-set-families), which has a direct compression proof. Substituting arbitrary nonnegative odds gives
$$
 \mu(W\vee H)\ \ge\ \mu(W)\,\mu(K)                                  \tag{5}
$$
for every product probability measure, with deterministic bits allowed by continuity. If $W$ is stable under adding each $H_e$, then $W\vee H\subseteq W\cap K$, so the two events are positively correlated even when $W$ is not increasing. For example $W=\{\varnothing,\{1,2\}\}$ is stable under adding $\{1,2\}$.

## 4. Inequalities on traces of a union-closed family

Suppose $F$ contains the rows $C\cup H_e$ with fixed core $C$ disjoint from $S$. Fix any occupied trace on the remaining points. Within this trace let $W$ be the distinct projections onto $S$, and $W_C$ the projections of the rows containing all of $C$. Then
$$
 W\vee H\subseteq W_C,\qquad
 P_{W_C}(z)\prod_{i\in S}(1+z_i)\ \ge_{\rm coeff}\ P_W(z)P_K(z).
$$
Indeed we can add a required row without altering the exterior trace. These are integer inequalities on each interval, using (4) with $W_C$ on the left. For one core point $i$, let $d_i,m,r_i$ be its degree, the row count, and the number of pairs differing only at $i$ in this trace. The estimate at all ones is
$$
 d_i\ \ge\ \frac{|K|}{2^{|S|}}(m-r_i).
$$
All overlaps in the list of remainders enter through $K$. The [core theorem](cores.md) gives the sharp average frequency bound for any core size.

## Verification

Run with Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker expands both sides of (1) as formal polynomials for every subfamily of the cube on up to three points. It also uses every nonempty union-closed family on four points and every nonempty core, taking **all** remainders of rows containing the core. The checks include 867,825 interval inequalities. The general matching and the preservation of label counts follow from (1).

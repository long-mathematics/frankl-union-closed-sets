# Comparing a large restriction with the rest of the family

Research draft for independent review · 11 December 2026 · [Six-point argument](components.md) · [Four-generator replay](four_checks.txt)

**Update.** The [overlap argument](overlap.md) raises the generator minimum to six and proves that at least one quarter of selections must repeat unions.

**Theorem.** Let $\mathcal F$ be a strict counterexample, with the empty member included. Restrict to the members contained in a set of points $V$, retaining at least half the family. Among the union-irreducible nonempty generators contained in $V$, there is a **single connected component** with all the following properties.

* It spans at least seven points and has at least five generators.
* Some generator in it has no private point within the component.
* No point belongs to all its generators. The component fails the fractional packing test (3) below.

Here generators are joined when they intersect. A private point of a generator belongs to no other generator in the component. The restriction may be the members avoiding any one point of the original family. No assumption on the generators outside the restriction is needed.

The private-point conclusion holds for arbitrarily many generators of arbitrary sizes with unrestricted overlaps. We also obtain a [quantitative bound](#3-counting-repeated-unions) on the number of generator selections giving repeated unions. Only the exclusions through six points or four generators need enumeration.

## 1. A local question sufficient for Frankl

Write $\mathcal A$ for the restriction, $\mathcal B$ for the other members, $a=|\mathcal A|$, $b=|\mathcal B|$, and $\alpha=a/(a+b)$. As in the [six-point argument](components.md), $\mathcal A$ is a Cartesian product of the families of unions in its components, each including its empty union. Let $H$ be one of these families, $U$ its support, and $l=|H|$. Write $p_i(H)$ for the uniform frequency and $q_i(H)=1-p_i(H)$.

A nonempty union-closed family $W$ on $U$ is **stable under $H$** if $X\cup Y\in W$ for $X\in H,Y\in W$. In particular it contains $U$.

Consider the following implication, with $W$ allowed to be **random** among such families.
$$
 \boxed{\quad
  \mathbb E p_i(W)<q_i(H)\ \ (i\in U)
  \quad\Longrightarrow\quad \mathbb E\ln|W|>\ln l .
 \quad} \tag{1}
$$
Each inner frequency is uniform on the distinct rows of the realized family. The outer distribution is arbitrary.

**Reduction.** In a strict counterexample at least one component fails (1). For $b>0$, draw a uniform $Y\in\mathcal B$. Fixing the exterior $Y\setminus U$ gives a nonempty family $W_0$ of possible traces on $U$. It is union-closed and stable under $H$ because $\mathcal B$ is closed under adjoining members of $\mathcal A$. Conditional on that exterior the trace is uniform. Use $H$ as $W$ with probability $2\alpha-1$ and $W_0$ otherwise. Then
$$
 p_i(H)+\mathbb E p_i(W)
 =2\alpha p_i(H)+2(1-\alpha)\mathbb E p_i(W_0)
 =2p_i(\mathcal F)<1 .
$$
Thus (1) would force
$$
 H_{\rm ent}(Y\cap U\mid Y\setminus U)=\mathbb E\ln |W_0|>\ln l .
$$
Here $H_{\rm ent}$ denotes Shannon entropy in nats. If every component obeyed (1), summing the conditional entropies over the disjoint supports would give $\ln b>\ln a$, by the chain rule. If $b=0$, just take $W=H$, a direct failure of (1) in any component. No component at all would give $a=1$, hence at most two rows, impossible.

A [related two-draw comparison](equivalence.md#5-the-local-question-with-two-stable-families) replaces $\mathbb E\ln|W|$ by $\mathbb E\ln|W\vee W'|$ for an independent copy $W'$. That statement is equivalent to Frankl.

The [large-block examples](shadows.md#5-why-union-closure-matters-beyond-the-threshold) disprove the variant of (1) where the auxiliary families are only required to be stable. They do not satisfy the union-closure hypothesis on $W$.

This identifies the scope of the local question. Proving (1) for every connected $H$ with nonempty support and the empty member would prove Frankl. We have not proved the converse. Knowing one abundant point of $H$ leaves open what happens in the other stable families. For one useful special case, if a point is common to all nonempty members of $H$ then $q_i(H)=1/l$ there. Since $p_i(W)\ge1/|W|$, Jensen gives (1).

The failing component in the reduction must also pass inequality (1) of the [six-point argument](components.md#1-forcing-a-point-using-one-member), which is necessary for every component in the actual counterexample. Any component on at most six points would therefore have a common point or would split. This gives the first size restriction.

## 2. A fractional packing test

For a fixed $W$ take a uniform row $Z$. For each nonempty $S\in H$, every exterior $Z\setminus S$ has a trace equal to $S$. Hence for $i\in S$,
$$
 H_{\rm ent}(Z\cap S\mid Z\setminus S)\ge -\ln p_i(W).
$$
Indeed the conditional entropy is the mean log of the trace count, and the mean reciprocal count is at most $p_i(W)$. For nonnegative weights $\gamma_S$ such that $\sum_{S\ni i}\gamma_S\le1$ at every point, the chain rule gives
$$
 \ln |W|\ \ge\ \sum_S \gamma_S H_{\rm ent}(Z\cap S\mid Z\setminus S).
 \tag{2}
$$
Read all the points in a fixed order. In the summand for $S$ each point of $S$ is conditioned on at least its full past, and its total coefficient is at most one.

Averaging (2) and using Jensen again proves (1) whenever
$$
 \boxed{\qquad
 \sum_{S} \gamma_S\max_{i\in S} \ln\frac1{q_i(H)}
 \ \ge\ \ln l .\qquad} \tag{3}
$$
The strictness comes from the hypothesis in (1). It suffices to search over weights on generators, since for each $S$ we can move its weight to a generator inside $S$ containing its chosen point.

**All generators with a private point.** Suppose there are $g$ generators, each having a private point. All $2^g$ selections give distinct unions. If $d_i$ generators contain $i$, then $q_i(H)=2^{-d_i}$. Give each generator $S$ weight $1/D_S$ where $D_S=\max_{i\in S}d_i$. At a point $i$ the $d_i$ summands are at most $1/d_i$ each. Each generator contributes $\ln 2$ to (3), proving it with equality.

For example, if all generators lacking a private point in the original family share a point $x$, Frankl holds. Indeed upon avoiding $x$ every remaining generator still has a private point. The same reasoning allows private points to appear only **after** deleting the generators containing $x$.

## 3. Counting repeated unions

Here take $a>b>0$ and let $g$ count the generators of the **whole restriction** $\mathcal A$. Define $\eta=1$ if $a+b$ is odd and $\eta=2$ otherwise. Let $d$ be the minimum of $D_S$ over the generators that meet another generator. Such generators exist by the private-point result, and $d\ge2$. Then
$$
 \boxed{\quad
 2^g-a>(2^{d-1}-1)(a-b)+2^{d-1}\eta .
 \quad} \tag{4}
$$
The left side counts the extra selections after retaining one representative per distinct union. For $V$ omitting just $x$ we have $b=\deg_{\mathcal F}(x)$, so the bound uses the actual degree of the point removed.

For any nonisolated generator $S$ take a maximizing point $i$ with $D=D_S$. At most $2^{g-D}$ members of $\mathcal A$ miss $i$. Since the degree in $\mathcal F$ is at most $(a+b-\eta)/2$,
$$
 b\,p_i(\mathcal B)\le 2^{g-D}-(a-b+\eta)/2 .
$$
If (4) failed, the right side would be at most $b\,2^{-D}$ since $D\ge d$. For an isolated generator any of its points occurs in half of $\mathcal A$, so its frequency in $\mathcal B$ is below $1/2$. Apply (2) to a uniform member of $\mathcal B$ with weights $1/D_S$ as before. Exterior traces include all points outside the restriction. We obtain $\ln b\ge g\ln2$, contrary to $b<a\le2^g$.

## 4. A test using one row

This second sufficient condition for (1) can use just a few chosen points (markers), with nonnegative prices $c_i$ and $c(T)=\sum_{i\in T} c_i$. Write $P$ for the set of markers. For any $T\subseteq P$ let
$$
 R_T=\{T\cup(X\cap P):X\in H\},\qquad
 b_T=\sum_{R\in R_T}(c(R)-c(T)).
$$
Suppose, for all $T$ and all integers $k\ge |R_T|$,
$$
 \ln(k/l)+c(T)+b_T/k\ \ge\ \sum_{i\in P}c_i q_i(H). \tag{5}
$$
Then (1) holds if at least one price is positive. In a realized $W$ of size $k$, choose a row of minimum price and let $T$ be its trace. Adjoining $H$ to this row forces all the traces $R_T$ in distinct rows. Each remaining row costs at least $c(T)$. Thus the mean price is at least $c(T)+b_T/k$. Average (5) to obtain the claim. For fixed $T$ the $k$-dependent part is minimized at one of the integers $\max(|R_T|,\lfloor b_T\rfloor)$ and the next integer, by differentiation.

## 5. Components with at most four generators

For each point record the nonempty subset of generators containing it, as a bit mask. Keep one marker per distinct mask. Multiplicities do not change $l$, the $q_i(H)$ of these markers, or the load of a generator packing. A full mask gives a common point, already handled. For $g=1$ this always occurs.

The [verifier](check_four.py) enumerates subsets of the $2^g-2$ nonempty proper masks, retaining one representative under permutations of generators. For connectivity every nontrivial cut of the generators must be crossed by some mask. A generator is rejected if it equals a union of others. This accounts for every possible component. These calculations never identify different points in $W$ on the assumption that their columns agree in $H$.

| Generators | Patterns | Packing | Equal prices | Unequal prices | Path below |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 9 | 6 | 3 | 0 | 0 |
| 4 | 875 | 743 | 130 | 1 | 1 |

* For (3) try weights in $\{0,2,3,4,6\}/6$, clearing denominators and exponentiating to compare integers. These choices only need to suffice when the test succeeds.
* For (5) try at most five markers with common price a positive tenth up to 15. On masks $(3,4,6,8,9)$ use prices $(1,1/2,3/2,1/2,3/2)$. The code checks (5) using integer lower and upper bounds for logarithms scaled by $10^{12}$. After reducing to $1\le x\le2$ put $z=(x-1)/(x+1)$. The positive series for $\ln x$ through degree 41 in $z$ has tail at most $2z^{43}/(43(1-z^2))$.
* The remaining pattern requires the additional projection argument below.

## 6. The path with masks 3, 6, 9

Let $C,D,E$ be the nonempty disjoint groups of points carrying these respective masks. The generators are $C\cup E,C\cup D,D,E$. Their unions give $l=7$, with omission probabilities $4/7,3/7,3/7$ on the three groups. Fix one marker per group. Let $W$ have $k$ rows, $r$ occurrences of the $C$ marker and $s$ total occurrences of the $D,E$ markers.

There are at most $r$ traces on $D$, by adjoining $C\cup E$ to each row. The resulting rows contain the $C$ marker and retain the traces on $D$. Thus the number of choices on $D$ given any exterior is at most $r$. Each exterior permits the full $D$ trace. The same reasoning applies to $E$, so $sr\ge2k$.

Write $u,v$ for the frequencies of the $D,E$ markers. Reading $C$ first gives entropy at least $f(r/k)$, with $f$ binary entropy. The conditional bound from Section 2 on the disjoint blocks $D,E$ gives
$$
 \ln k\ge f(r/k)-\ln u-\ln v\ge f(r/k)-2\ln(s/(2k)).
$$
Equivalently $s^{2k} r^r(k-r)^{k-r}\ge (4k^2)^k$, with $0^0=1$. The [integer replay](four_checks.txt) checks for $1\le k<64$, $1\le r\le k$, $1\le s\le2k$ subject to these two restrictions that
$$
 \ln(k/7)+r/k+7s/(4k)>29/14 .
$$
For $k\ge64$ this follows from $\ln(64/7)>29/14$. Average the inequality using (1)'s hypothesis and $4/7+(7/4)(6/7)=29/14$. This proves (1), finishing the classification.

## Replay

Run `python3 -IB check_four.py | diff -u four_checks.txt -` with Python 3.10 or later. The program uses only the standard library. Numerical optimization was used in exploration. The replay searches directly for the certificates and checks the path argument without a solver. The private-point and repeated-union results use no classification or numerical input.

The general comparison (1) remains a research question. The proof and program were prepared with AI assistance for independent review.

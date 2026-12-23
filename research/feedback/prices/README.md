# A dual test for local allocations and a strict gain from minimal rows

[Feedback](../feedback/) · [Original sufficient criterion](../../../generators/two-laws/core.md) · [Triple equality](../../triple-equality/) · [Exact checks](check.py) · [Research log](../../ongoing.md)

**Research draft for independent review, 23 December 2026.** Two observations give an explicit alternative when the local method fails and an extra frequency term when it succeeds. They allow arbitrary intersections. On the [17 minimal Frankl-complete triple patterns](../../triple-systems/) the method succeeds on 15 and provably fails on M3 and M4. The latter two remain Frankl-complete by the stronger certificates in that paper.

## 1. An exact alternative

Let $G$ be a finite nonempty collection of sets of size at least two, on their union $V$. A choice consists of $v\in e\in G$ and an ordering $j_0,\ldots,j_{k-2}$ of $e\setminus\{v\}$, where $k=|e|$. One unit on this choice gives weight one to $v$ and spends $2^r$ units on the ordered pair $(v,j_r)$.

Exactly one of the following holds.

* **Allocation.** Give nonnegative masses to choices with total mass one. Write $w_v$ for the mass centered at $v$. For every $v\ne j$, the amount spent on $(v,j)$ is at most $w_j$.
* **Prices.** There are nonnegative numbers $z_{vj}$ on the ordered pairs, with $d_v=\sum_{i\ne v}z_{iv}>0$, satisfying
$$
              \sum_{r=0}^{k-2}2^r z_{v j_r}>d_v                      \tag{1}
$$
for every choice. It suffices to test the order of **decreasing** prices. Prices may be taken integral.

To see this, associate to each choice the vector of expenditures minus the allowed amounts, so a choice centered at $v$ contributes $-1$ to every $(i,v)$ with $i\ne v$. An allocation exists exactly when the convex hull of these vectors meets the nonpositive orthant. Otherwise strict separation gives a nonnegative price vector with positive scalar product against every choice. This is (1). One can perturb to strictly positive rational prices and clear denominators. Conversely averaging (1) against an allocation contradicts the expenditure bounds. Sorting follows by interchanging an inverted pair.

The allocation is equivalent to the [local capacity program](../feedback/). For a fixed incidence $(v,e)$ of mass $a$ the possible expenditure vectors, allowing extra unused capacity, are exactly the nonnegative vectors $B$ satisfying
$$
                \sum_{j\in S} B_j\ge (2^{|S|}-1)a
                \qquad(S\subseteq e\setminus\{v\}).
$$
Necessity follows by summing the smallest powers. For sufficiency, if $B$ were outside the convex hull of the permuted vectors $a(1,2,4,\ldots)$ plus the nonnegative orthant, a nonnegative linear functional would be strictly smaller at $B$ than anywhere in that hull. Order its coefficients decreasingly. The functional is a nonnegative sum of prefix sums, and every prefix is minimized simultaneously by the displayed increasing powers. This contradicts the inequalities.

## 2. An explicit strict term

Let $F$ be any union-closed extension of $G$, possibly with extra points. Let $\mu$ be a positive probability law on $F$ increasing under inclusion, $p_v=\Pr(v\in X)$ and $\mu(\varnothing)=0$ if the empty set is absent. Write $w(Y)=\sum_{v\in Y\cap V} w_v$ and let $\mathcal M$ be all inclusion-minimal nonempty members of $F$ of size at least three. For any allocation,
$$
 \boxed{\quad
 \sum_{v\in V} w_v(2p_v-1)\ \ge\
 \sum_{Y\in\mathcal M}w(Y)
 \left(\mu(Y)-\frac{|Y|-1}{2^{|Y|-1}-1}\mu(\varnothing)\right).
 \quad}                                                               \tag{2}
$$
For uniform counting, each such row contributes at least $w(Y)/(3|F|)$. In particular, for linear systems of sets of size at least three prescribed as minimal members, Frankl-completeness implies **strict** abundance on the support in every such extension. Indeed the [linear characterization](../../../generators/completeness/) gives an allocation and every positive-weight point lies on some prescribed member.

**Proof.** Use the [original charge argument](../../../generators/two-laws/core.md). A paired occurrence and omission at point $v$ contribute nonnegative net weight since the larger member has at least the mass of the smaller one. An unpaired omission at $X$ sends its assigned incidence mass times $\mu(X)$ to an inclusion-minimal row $Y$ between $X\cup\{v\}$ and $X\cup e$. The original proof bounds all charges at $Y$ by the sum of its unpaired occurrence weights. This remains valid after multiplying the budget by $\mu(Y)$ since every source is contained in $Y$.

At a minimal $Y$ of size $k\ge3$ all occurrences are unpaired, and only the empty row can send a charge. For fixed $v\in Y$ every contributing edge contains $Y$. Its budget on the other $k-1$ points of $Y$ is at least $2^{k-1}-1$ times its assigned mass. Summing over these edges and using the ordered-pair budgets bounds the total assigned mass for $v$ by $w(Y\setminus\{v\})/(2^{k-1}-1)$. For $v$ outside $V$ the assigned mass is zero. Sum over $v\in Y$ and subtract from $\mu(Y)w(Y)$ to obtain (2).

## 3. What a counterexample must satisfy

Apply Section 1 to the nonempty members of any strict counterexample. It has no singleton or pair, so an allocation is impossible. The same holds for the [minimum weighted obstruction](../../triple-equality/#3-a-weighted-reduction-of-the-unrestricted-problem) because all its minimal nonempty members have size at least three and every positive allocation uses an edge all of whose points have positive weight. Such an edge contains a minimal member, giving strictness by (2).

Consequently one price matrix works simultaneously for **every** nonempty row $e$, and hence for any union-irreducible generating list. Conversely for the price test it suffices to check the inclusion-minimal rows through each $v$, since inserting extra nonnegative prices cannot decrease the minimum ordered sum. Averaging (1) over the orders yields a useful necessary condition for each row of size $k$,
$$
  \sum_{\substack{v,j\in e\\v\ne j}} z_{vj}>
             \frac{k-1}{2^{k-1}-1}\sum_{v\in e} d_v .
$$
For a triple, more than two thirds of the total price entering its three points must come from those points themselves. The simultaneous sorted inequalities are stronger. They do not suffice to produce a counterexample.

## 4. Exact finite replay

Run the following here.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [witnesses](witnesses.json) were found by linear programming and converted to integers. The verifier uses only the Python standard library. Each order is stored as its center, its first and second points and its mass, without normalization. For a price certificate, the diagonal stores intermediate bounds strictly larger than the incoming prices and at most every sorted cost. The [output](checked.txt) reports both strict margins. The 17 input systems are read from the archived certificates. Their Frankl-completeness is a separate input only to the assertion that M3 and M4 illustrate a limitation of the method.

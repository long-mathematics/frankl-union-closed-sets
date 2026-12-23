# Strict abundance for minimal triples and a reduction of the equality case

[Triple systems](../triple-systems/) · [Equality case](../equality/) · [Verifier](check.py) · [Output](checked.txt) · [Research log](../ongoing.md)

**Computer-assisted research draft for independent review, 23 December 2026.** Let $F$ be a finite union-closed family, with the empty set optional. Call a member minimal if it is nonempty and contains no smaller nonempty member. Use either the uniform law or any positive probability law $\mu$ on $F$ increasing under inclusion. Write $p_i=\Pr_\mu(i\in A)$.

## 1. One minimal triple suffices in each of the 17 patterns

Suppose $F$ contains one of the seventeen systems in Table 2 of the [triple-systems paper](../triple-systems/main.tex), on support $S$. If **even one** of its triples is minimal in $F$, then
$$
                         \max_{i\in S}p_i>1/2.                       \tag{1}
$$
This applies to any occurrence of the pattern, with arbitrary exterior points. More precisely, if every $p_i\le1/2$ on $S$, then they all equal half and in **every occupied exterior fibre** the traces on $S$ satisfy the following.

* The empty trace occurs.
* Each of the specified triples has a nonempty proper subset among the traces.
* The probabilities of all rows in the fibre are equal.

In particular the family is closed under deleting all of $S$ at once. Minimality in (1) refers to inclusion among nonempty members. A join-irreducible member can still contain smaller nonempty members.

### Proof and finite certificate

Write $P$ for the chosen triples. A test is a nonempty union-closed family $H$ on $S$ stable under adjoining any $t\in P$. It contains $S$ by repeated adjunction. Each occupied exterior fibre gives a test. Every nonempty upper subset of a test is again a test, including every nonempty upper level set of the row probabilities within a fibre.

With the positive integer weights $w_i$ from Table 2 and $h_a={\bf1}_{a\in H}$, the certificate in the paper expresses a positive multiple of
$$
 B(H)=\sum_{a\subseteq S}\left(2\sum_{i\in a}w_i-\sum_{i\in S}w_i\right)h_a
$$
as a positive linear combination of rows
$$
             h_z+(|X|-1)h_b-\sum_{x\in X}h_x\ge0.                     \tag{2}
$$
Here each $x$ forces $z$ by adjoining triples and any two distinct $x$ in $X$ have union $b$. With one $x$ present, $z$ suffices. With at least two present, $z$ and $b$ suffice. Thus $B(H)\ge0$, and equality forces **each individual row** (2) to vanish.

We verified the following implications of these simultaneous equations on Boolean variables with closure and adjunction.
$$
 B(H)=0\quad\Longrightarrow\quad
 h_\varnothing=1,\qquad
 \sum_{\varnothing\ne a\subsetneq t} h_a\ge1\quad(t\in P).            \tag{3}
$$
The [checker](check.py) rebuilds the weighted identity and checks every force and union before using the equations. It first imposes $h_S=1,h_\varnothing=0$. It then imposes $h_S=h_\varnothing=1$ and forbids all six proper nonempty subsets of one triple at a time. Every case ends in a contradiction.

For clarity, in a partially assigned equation write $\sum c_jh_j=r$ on the undecided variables. The left side lies between the sum of negative coefficients and the sum of positive ones. If $r$ lies outside this interval, discard the branch. If its distance from either endpoint is smaller than $|c_j|$, the corresponding variable must take its endpoint value. Apply union and triple adjunction to known members. When propagation stops, split on an undecided variable and require a contradiction in both children. The branching score affects only the order. A branch with no remaining equation and no contradiction fails the verification.

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [replay](checked.txt) checks 13,004 expanded rows, visits 101 nodes in the empty-trace exclusions and needs only the 65 roots for the individual triple exclusions. It uses the [archived data](../triple-systems/anc/certificates/) from [revision 90bfc79](https://github.com/long-mathematics/frankl-union-closed-sets/tree/90bfc79a71705db9ce75c5de3a17670b3801c7b9/research/triple-systems/anc/certificates).

Now sum the weighted balances over fibres, decomposing their masses into positive combinations of indicators of upper level sets. This gives $\sum_i w_i(2p_i-1)$, nonnegative by (2). If all marked frequencies are at most half, every term of this decomposition is tight and all marked frequencies equal half. Apply (3) to the whole fibre and to its highest level set. The empty trace maximizes probability in that fibre and also minimizes it by monotonicity. Hence the law is constant there. In the fibre with empty exterior, present because the triples themselves occur, the second assertion of (3) contradicts any specified minimal triple. This proves (1).

## 2. Exact thresholds when the prescribed triples must be minimal

For a nonempty system of triples prescribe that **all** its triples be minimal members. The infimum of the maximum marked frequency is unchanged from [Theorem 1 of the paper](../triple-systems/). In every case **the infimum is unattained** in finite extensions.

Indeed a system containing one of the seventeen patterns now gives strict abundance by (1). The upper bound $1/2$ follows by using the union closure of the triples and the empty set at empty exterior, and the full marked cube at every nonempty exterior on a growing set of new points. This preserves minimality and gives convergence to half. Otherwise each component is one of the seven paths. The paper already gives strict lower bounds for uniform counting. For increasing weights the non-strict bounds hold on every upper level set of every fibre by the path certificates. Strictness follows from the positive contribution of the lowest level in the pure fibre, which contains the prescribed triples and obeys the strict bound of the paper. For the matching constructions the paper's tag lemma uses only unions of triples and the empty set at empty exterior. This remains true on taking the product across components. Thus all prescribed triples remain minimal.

Consequently, if all point frequencies are at most half, the system of **minimal triples** is a disjoint union of the seven types of paths. There are at most $n/2$ such triples on $n$ points, since a path of $j$ triples uses $2j+1$ or $2j$ points. This conclusion includes exact-half families.

## 3. A weighted reduction of the unrestricted problem

Call a pair $(F,\mu)$ an obstruction if it is separating on its nonempty union, has increasing positive probabilities, has every $p_i\le1/2$, and is not a power set with its uniform law.

**Equivalence.** Frankl's conjecture fails if and only if an obstruction exists. A strict failure gives one after identifying identical columns. For the reverse direction, assume Frankl. For uniform counting use the [equality theorem](../equality/). Otherwise decompose $\mu$ into a probability mixture of uniform laws on its nonempty upper level sets, choosing a random family $A$. At least two different families have positive probabilities. The union product of two upper families is exactly their intersection, since any common row can be used twice. For independent draws $A,B$ this gives
$$
 \mathbb E\log |A\vee B|<\mathbb E\log |A|.
$$
Indeed $A\cap B$ is always nonempty because of the top, and is properly contained in $A$ with positive probability. Every further draw can only decrease the intersection. Apply the [strict descent lemma, Section 1](../../tensor/amplification/descent/) to lower every averaged frequency by a common positive fraction in the limit. A sufficiently large finite family violates Frankl, a contradiction.

**Projection.** An obstruction of minimum ground size has no proper nonempty set $U$ with $A\cap U\in F$ for every $A\in F$. Indeed the projection to $U$ has an increasing law. For traces $x\subseteq y$ the fibre at $x$ injects into that at $y$ by adjoining the pure member $y$, which can only increase row masses. Separation survives. By minimality the projection is a uniform power set. All these injections are then onto and preserve each mass. Comparing every trace with the empty trace shows that the family and law split as the product of a uniform cube on $U$ and the remaining marginal. This marginal is increasing, separating and has all frequencies at most half. Minimality gives a uniform power set there too, a contradiction.

A minimum obstruction therefore has no singleton or pair. For a singleton, adjoining it already matches each omission with an occurrence of at least the same mass. For a pair, within any occupied exterior fibre the full pair occurs and has at least the mass of the empty trace. The sum of the two frequencies minus one is the total full-pair mass minus the total empty-trace mass, hence equality forces the empty trace in every fibre. In both cases deletion is available and the projection argument applies if the complement is nonempty. On a one- or two-point ground the conclusion follows directly, since in the pair case the two singleton masses must agree, and separation forces them to be positive. Monotonicity between the empty and full traces then makes every mass equal.

Thus **all triples** of a minimum obstruction are minimal, and Section 2 restricts them to the seven paths.

**Two more necessary conditions.**

1. For each $i$, draw arcs $i\to j$ to every other point $j$ of every inclusion-minimal member containing $i$. This directed graph is strongly connected. Indeed a subset $U$ admits no arc leaving it precisely when $A\cap U$ belongs to $F$ for every member $A$ with nonempty intersection. Necessity follows by applying intersection to a minimal member through $i$. For sufficiency, cover $A\cap U$ by minimal members through its individual points inside $A$. If the empty set is absent, add it with positive mass no larger than the least existing mass and renormalize. This gives another minimum obstruction, with the same graph, since the new frequencies are strictly below half. Now the projection argument also covers empty intersections. A proper nonempty sink component would contradict it.
2. For each $i$ whose incidence column contains no other column, there is a $j$ with $\Pr(j\in A\mid i\notin A)>1/2$. Indeed every other point occurs in this zero section. If all its conditional frequencies were at most half, identifying identical columns and applying minimality would make them all exactly half. Then all the frequencies after erasing $i$ in the one section are at most half too, by total probability. Apply minimality again after identifying identical columns. The one section must contain the empty trace, giving a forbidden singleton. In particular the indicated pair has strictly negative covariance. The condition applies at every minimum-frequency point.

The reduction leaves open whether any such weighted obstruction exists. The strict triple conclusion is unconditional on Frankl, subject to verification of the finite checks.

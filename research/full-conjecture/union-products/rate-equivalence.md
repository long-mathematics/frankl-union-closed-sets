# Frankl as an inequality for optimized entropy rates

Research draft for independent review · 11 December 2026 · [Exact product rates](product-rates.md) · [Earlier equivalences](equivalence.md) · [Arithmetic checks](rate_checks.txt)

Take a finite nonempty ground $V$. Call a probability law $\mu$ admissible here if its support $A$ is a nonempty union-closed family on $V$ and
$$
 x,y\in A,\quad x\subseteq y\quad\Longrightarrow\quad\mu(x)\le\mu(y).
$$
This includes uniform laws. For $X\sim\mu$ put $p_i(\mu)=\Pr(i\in X)$. Use natural logs. Write
$$
 c_\mu(S)=T_S(\mu),\qquad j(\mu,\nu)=T_V(\mu,\nu)
$$
with $T$ from the [rate theorem](product-rates.md#1-a-finite-optimization). Thus $c_\mu(S)$ is the maximum entropy after moving mass from each projection $X\cap S$ to a superset in $\pi_S A$. If $\nu$ has support $B$, then $j(\mu,\nu)$ is the maximum of $H(Z)$ over joint laws with
$$
 X\sim\mu,\qquad Y\sim\nu,\qquad X\cup Y\subseteq Z\in A\vee B.
$$
Here $A\vee B=\{a\cup b:a\in A,\ b\in B\}$. No independence of $X,Y$ is assumed in this maximization. The independence in the next theorem concerns the **choice of laws**.

The [exact search](rate-search.md) reduces a strict failure to at most $n-1$ priced projections and an integer comparison. It includes an exact solver for small rational laws and a separate verification mode.

The [three-law perturbation](dispersion/) gives a strictly positive correction in the two-law assertion whenever one atom of the mixture has nonuniform row probabilities.

## 1. Two equivalences

**Theorem.** Each of the following assertions, over all finite grounds, is equivalent to Frankl's union-closed sets conjecture.

1. Draw $\mu,\nu$ independently from any common finite distribution on admissible laws. Put $p=\max_i\mathbb E p_i(\mu)$, $L=\mathbb E H(\mu)$, $J=\mathbb E j(\mu,\nu)$. Then
$$
 \boxed{\quad J\ge 2(1-p)L.\quad} \tag{1}
$$
2. For each admissible law there exist weights with
$$
 \boxed{\quad
 w_i\ge0,\qquad w(V)=H(\mu),\qquad
 w(S)\le c_\mu(S)\quad(S\subseteq V),\qquad
 \sum_i p_i(\mu)w_i\ge H(\mu)/2.
 \quad} \tag{2}
$$
In either assertion one can even restrict the test to uniform laws and still have equivalence to Frankl. We have not proved the unrestricted inequalities.

**Proof.** For a fixed uniform law on a union-closed family of size $m\ge2$, $j(\mu,\mu)=\ln m$ by using equal inputs and the output alphabet bound. Either assertion then implies Frankl. Families of size one with nonempty union are immediate.

Conversely suppose Frankl holds and consider any finite distribution as in (1). Replace each support with the upward closure of one type on $N$ blocks, as in the [rate theorem](product-rates.md#21-achieving-the-rate), with letter proportions tending to the prescribed law. Give each new family its original selection probability. By the [averaged product formulation](equivalence.md), Frankl implies the inequality for the average log size of ordinary union products of these families, with the maximum frequency taken after averaging. Divide by $N$ and take limits. Each normalized log size tends to the respective input entropy, each normalized log product size to $j$, and each point frequency to the corresponding marginal by [uniform counting](product-rates.md#3-uniform-counting-for-increasing-input-laws). Every position has the same frequency for a given point. This proves (1).

For (2) apply the [ordinary projection formulation](equivalence.md#4-an-equivalent-condition-on-the-projections-of-one-family) to the $N$-block family of one law. Average the weights over the $N$ copies of each point, dividing the totals by $N$. For each $S$ use the projection constraint on all copies of $S$ together. Its right side divided by $N$ tends to $c_\mu(S)$ by the rate theorem. The weights are bounded by their total, at most $\ln|A|$. A convergent subsequence gives (2).

For a fixed admissible law one has $j(\mu,\mu)=H(\mu)$ as well. Use the same input twice for the lower bound and the increasing probability comparison of the [rate theorem](product-rates.md#1-a-finite-optimization) for the upper bound. This case is related to [Peng's coupling equivalence, Theorem 9.1](https://hexagonmath.org/pdf/2612.00255v1#page=14). The two-law assertion compares different supports as well as different probabilities, and uses the full enlarged-output optimization.

## 2. Why the estimates change

For uniform input the new capacities never exceed the older log cardinalities. Unlike log cardinality, the value can distinguish a projection with very unequal fibre sizes from a uniform projection of the same size. A strict failure in either of (1) or (2) gives a strict failure of the earlier finite formulation for some finite power. In (2) this follows from compactness, since otherwise there would be a subsequence of powers with feasible weights.

For example take the empty row plus all rows containing a root $x$ and any subset of $a\ge1$ leaves. Put $b=2^a$, $m=b+1$, $q=1/m$ and let $\mu$ be uniform. The new capacities are exact,
$$
 c_\mu(S)=
 \begin{cases}
 |S|\ln2 & x\notin S,\\
 h(q)+(1-q)(|S|-1)\ln2 & x\in S,
 \end{cases}
$$
where $h$ is binary entropy. Without $x$ the projection is a mixture of the empty row and a uniform cube, so the excess empty mass can be redistributed upward to reach uniformity. With $x$ the projection masses are increasing on the projected support, giving the second formula. For $S=\{x\}$ the former log size was $\ln 2$, whereas $h(q)$ tends to zero.

Deleting one leaf in (2) forces its weight to be at least $(1-q)\ln2$. The optimum weighted frequency is attained by giving exactly this to every leaf and $h(q)$ to the root. Indeed these weights are feasible and the root has the greatest frequency. The excess of the optimum above half the total entropy is
$$
 \frac12\big((1-2q)h(q)-a q(1-q)\ln 2\big).
$$
This is positive. Multiply twice the expression by $m^2$ to obtain $(b^2-1)\ln(1+1/b)-a\ln2$, which is at least $b-1-\ln b>0$. It tends to zero before scaling. The star calculation is one ingredient of the [counterexample to the conditional entropy upper bound](conditional-obstruction.md), which leaves (1) and (2) open.

## 3. Computing a one-input capacity

Let $P$ be the projection law on its support $B$. One has
$$
 c_\mu(S)=\min_{v}\left(-\sum_{y\in B}P(y)\ln v(y)\right), \tag{3}
$$
where $v$ ranges over positive increasing probability vectors on $B$ (allowing equality along the order). This is a case of the [isotonic entropy projection in the earlier insertion work](../../../tensor/insertion_generalization/insertion_theorems.md#theorem-3-transport-isotonic-kl-and-decoder-duality). Here is a direct proof.

Let $v$ maximize entropy among outputs of allowed upward transports from $P$. Its entries are all positive, since mixing in a little of the strictly positive $P$ improves entropy at a missing value. It is increasing, since transferring a little mass from a larger probability to a smaller probability above it would otherwise improve entropy. In any transport attaining $v$, mass can be transported from $y$ to $z$ only when $v(y)=v(z)$. Otherwise returning a little of that mass to $y$ would improve entropy. Hence the cross entropy with $P$ equals $H(v)$. For every other positive increasing law, cross entropy with $P$ upper-bounds the attainable entropy by monotonicity and nonnegativity of relative entropy. This proves (3).

For a rational input this gives rational certificates. Give a transport with source masses $P$, supported on inclusions, with increasing column sums $v$, using only equal-$v$ pairs. These conditions certify the optimum. Grouping equal values shows they are the means of the original masses within their groups.

One cannot in general treat $S\mapsto c_\mu(S)$ as submodular. Take the uniform law on $\varnothing,\{1\},\{2\},\{1,2\},\{1,2,3\}$. The capacities on $\{3\}$, $\{1,3\}$, $\{2,3\}$ and the full ground are $\ln2,\ln3,\ln3,\ln5$. The projected masses on either pair are $2/5,2/5,1/5$ along a three-element chain, allowing uniform redistribution upward. The submodular inequality fails since $9<10$.

The arithmetic examples and the product checks are finite illustrations. No violation of (1) or (2) has been found. The proofs and code were prepared with AI assistance for independent review.

## 4. Replay

Run `python3 -IB check_rates.py | diff -u rate_checks.txt -` with Python 3.10 or later. For the 79,344 projections of nonempty union-closed families on four labelled points, the [checker](check_rates.py) compares the optimum to both endpoints with integer powers and rational flows tested by cuts. Of these, 52,436 have capacity strictly below log cardinality and 16,680 lie strictly between the two endpoints. Separate checks compare the two descriptions of the output on small type classes and test the circular sampling construction for rational conditional probabilities.

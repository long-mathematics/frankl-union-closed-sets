# Entropy weights for optional union-closed blocks

[Upper subfamilies](../) · [Common weights](../../../../../tensor/amplification/descent/weights/) · [Exact checks](check.py) · [Replay](checked.txt) · [Research log](../../../../ongoing.md)

**Research draft for independent review, 23 December 2026.** Suppose a new block of coordinates is available above an increasing condition on the old coordinates. We give one weighting that pays for all upper subfamilies simultaneously, with the full increase in log size assigned to the new block. This works even for an arbitrary union-closed block of $n$ rows if its availability is at most $1/(1+\sqrt n)$ and the condition satisfies the correlation hypothesis below. A bound on the largest frequency inside the block improves the exponent. We also give a rule for iterating this operation.

## 1. What is preserved

Use binary logs. A constant profile on a finite union-closed family $G$ means nonnegative weights on its points with
$$
  v(V)=\log|G|,\qquad 2\sum_i v_i q_i(U)\le\log|U|                 \tag{1}
$$
for every nonempty upper subfamily $U$ of $G$. Here $q_i(U)$ is the fraction omitting $i$ and upper means closed under moving to any larger row in $G$. By splitting an increasing probability mass function into its upper level sets and using entropy concavity, the right side becomes $H(X)$ for any increasing law $X$ on $G$, with the corresponding omission probabilities on the left. In particular, the weighted frequency is at least half if $|G|>1$.

Suppose $G$ has weights satisfying (1). Take a nonempty upper event $E$ of $G$, with $f=|E|/|G|$. Assume
$$
                |U\cap E|/|U|\ge f                                  \tag{2}
$$
for every nonempty upper $U$. Take a disjoint block with union-closed family $K$ containing the empty set, $n=|K|\ge2$. Form
$$
 F=\{(x,\varnothing):x\in G\}\cup(E\times K),\qquad
 g=\log(1+(n-1)f).
$$
Pairs mean unions on disjoint grounds. This family is union-closed and $\log|F|=\log|G|+g$.

**Theorem.** Keep all old weights. The following conditions each suffice to give new weights of total $g$ so that (1) holds on $F$.

* $K$ itself has a constant profile. Scale its weights by $g/\log n$.
* $g\le(\log n)/2$, equivalently $f\le1/(1+\sqrt n)$. No profile hypothesis on $K$ is needed.
* $n\ge27$, the largest uniform frequency in $K$ is at most $0.425$, and $g\le0.75\log n$.
* $n\ge64$, the largest uniform frequency in $K$ is at most $0.4045$, and $g\le0.78\log n$.

The frequency caps are hypotheses on the new block. They give no new unrestricted lower bound. Even a proof of abundance in an optional extension would by itself be weaker than (1). For example, when the old family is nontrivial, the marginal law on the old family is increasing and its own profile already supplies an abundant point.

## 2. Paying for the new states

Let $u$ be proposed new weights of total $g$. For $y\in K$ write $c(y)=2\sum_{i\notin y}u_i$, summing on the new ground. For a nonnegative vector $a$ indexed by $K$, use $0\log 0=0$ and write
$$
 B(a)=\left(\sum a_y\right)\log\left(\sum a_y\right)-\sum a_y\log a_y .
$$
This is homogeneous and superadditive by entropy concavity, using $0\log 0=0$.

In an upper subfamily of $F$, the old sections indexed by $y$ are upper in $G$. Let $a_y$ be their sizes. Applying (1) separately to them leaves exactly $B(a)$ to pay $\sum_y a_y c(y)$, after multiplying by the total row count. Put $A=a_{\varnothing}$. Each nonempty new state has a section containing the old bottom section intersected with $E$, so it has size at least $Af$. Also the nonempty section sizes are increasing under inclusion. Thus
$$
                a=A(1,f,\ldots,f)+a',
$$
where $a'$ is increasing, nonnegative and zero at the empty state. It suffices to check the inequality in (1) with weights $u$ on upper subsets of $K$ omitting the empty row, and to check the single inequality
$$
 (1+(n-1)f)g-(n-1)f\log f
 \ \ge\ 2(1-f)g+nf\mathbb E_{K} c(Y).                            \tag{3}
$$
Indeed the former bounds handle $a'$ by level sets and the latter handles the first vector. More generally if the minimum in (2) is $r<f$, substitute $r$ for $f$ in (3) and in the decomposition, keeping $g$ fixed and using $\log(1+(n-1)r)$ for the first logarithm on the left. This permits some negative correlations.

For the first case of the theorem, scaling cannot violate the upper inequalities and $\mathbb E_K c(Y)\le g$. Now (3) follows from
$$
 -(n-1)f\ln f\ge (n-1)f(1-f)\ge (1-f)\ln(1+(n-1)f).
$$
This extends the [single-point rule](../#2-the-constant-profile-and-a-construction-rule).

## 3. A profile available on every block

Read a uniform row $X$ of $K$ in any fixed coordinate order and let $h_i=H(X_i\mid X_{<i})$. Write $p=\max_i\Pr(i\in X)$ and $r_0=(\sqrt5-1)/2$. For **any** nonempty family $U$ stable under adjoining $K$, including upper subfamilies of $K$, we have
$$
 \sum_i h_i q_i(U)\le \min(1,2r_0-1+p)\log |U|,\qquad
 \sum_i h_i q_i(K)\le r_0\log n.                                  \tag{4}
$$
For the first factor 1, take an independent uniform $Y$ on $U$. Conditional on $Y$, the union reveals $X$ on the omitted coordinates. Their projection entropy is at least the sum of the corresponding $h_i$ by the chain rule. The union is supported on $U$.

For the other factor use the coordinatewise calculation in [Chase and Lovett, Corollary 3.2 and Claim 4.1](https://arxiv.org/pdf/2211.11689#page=2). With $k_i=H(Y_i\mid Y_{<i})$ it gives
$$
  2r_0\log|U|\ge 2r_0 H(X\cup Y)
       \ge \sum_i h_i q_i(U)+\sum_i k_i q_i(K).
$$
In detail, condition on both input histories and use the binary entropy inequality $2r_0 h(ab)\ge a h(b)+b h(a)$ at the two conditional omission probabilities. Independence separates the terms on averaging. The second sum is at least $(1-p)\log|U|$. Taking $U=K$ makes the sums equal and gives the last bound of (4).

Set $u_i=g h_i/\log n$. For $g\le\beta\log n$ the upper inequalities follow if
$$
              2\beta\min(1,2r_0-1+p)\le1.                           \tag{5}
$$
It remains to check (3). The second part of (4) gives the sufficient condition
$$
 (n-1)\ln(1/f)\ge (1/f+(2r_0-1)n-1)\ln(1+(n-1)f).                  \tag{6}
$$
The difference of the two sides is decreasing in $f$ for $0<f\le1$. Indeed $\ln(1+(n-1)f)/f^2\le(n-1)/f$ and the coefficient of the logarithm on the right is positive.

For $\beta=1/2$ substitute $f=1/(1+\sqrt n)$. Since $\ln(1/f)\ge\ln(1+(n-1)f)$ it suffices that $(2-2r_0)n\ge1+\sqrt n$, true for $n\ge4$. The two smaller blocks are chains with a constant profile. Give the full weight to any point of their least nonempty row. In these small cases use the first construction.

For the two larger exponents take $f=(n^\beta-1)/(n-1)$. Since $1/f\ge n^{1-\beta}$, it suffices that
$$
                 (n^\beta-1)(1/\beta-2r_0)\ge1.                     \tag{7}
$$
To see this, multiply (6) by $f$ and bound the right coefficient by $1+(2r_0-1)(n-1)f$. The [arithmetic check](check.py) verifies (5) and (7) at the stated endpoints. Both inequalities persist as the frequency decreases and the size grows.

## 4. Iterating the construction

Inside each block choose a list of nonempty upper events. Require that under uniform counting conditioned on **any intersection** of listed events, including the empty intersection, each listed event has nonnegative correlation with every upper event. An event containing the bottom is vacuous and may be discarded. Each new block can be made available at a conjunction of listed events of earlier blocks. After any number of such steps the same correlation property holds for the full list of events, so the theorem can be applied repeatedly.

Here is the induction. First, under any allowed conditioning, a conjunction of tests is positively correlated with every upper event. Condition on its factors one after another and use the assumed property. The intersections have positive probability because they contain the top.

Condition now on some old tests and some new tests. If any nonvacuous new test is prescribed, availability is forced. We get a product of the old law conditioned also on the availability tests and the new law conditioned on its prescribed tests. The property follows by averaging over the other factor.

Otherwise the old marginal is tilted by $1+(n-1)\mathbf1_E$. It is a mixture of the old conditioned law and that law further conditioned on $E$. Both components satisfy the property and the second increases the mean of every increasing function, by level sets. Thus the mixture still correlates each old test positively with every increasing function, by the covariance decomposition. The conditional mean of any upper event given the old row is increasing in that row, since the new state changes from forced empty to uniform when availability begins. This proves the property for old tests.

For a new test, its conditional covariance with any upper event given the old row is nonnegative by the block hypothesis. Its conditional mean is a constant times the availability indicator. The preceding mixture argument also applies to that indicator, which is a conjunction of old tests. Hence the covariance of conditional means is nonnegative too.

Every block can use its top as a test. A cube can use any one increasing event, by positive association of independent bits, or any collection of principal upper events, since conditioning on these fixes bits. Thus successive blocks may, for example, require a majority in each of several earlier cubes. The argument does not assume that arbitrary intersecting increasing tests on the same cube retain positive association after conditioning.

## 5. Replay and scope

Run `python3 -IB check.py | diff -u checked.txt -` in this directory. The [checker](check.py) compares rational powers using only integer and rational arithmetic. It checks the constants, a nine-row block at the square-root threshold, two successive tests including a non-principal test, and a case with negative correlation. The middle example uses the empty set, three pairs and the top as its second block, with the equal-weight profile from the [earlier note](../). The [results](checked.txt) are finite illustrations. The proof of (1) for arbitrary families remains open.
